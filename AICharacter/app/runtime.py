"""CharacterRuntime — сердце персонажа.

Связывает: аппрейзал → состояние → память → промпт → LLM → ответ.
Плюс «тик жизни»: пока пользователь молчит, персонаж живёт, скучает и иногда
пишет первым.
"""

from __future__ import annotations

import asyncio
import logging
import random
import re
import time
from dataclasses import dataclass
from typing import Callable

from .adaptation import AdaptationBlocked, AdaptationEngine, EMOJI_RE
from .affect import apply_stimuli, detect_stimuli, stimulus_summary
from .character import CharacterCard
from .goals import GoalBoard, Initiative, TriggerContext, TriggerEngine
from .llm.base import GenerationContext, LLMClient, LLMError
from .memory import Episode, MemoryStore, extract_facts
from .persistence import JsonStateStore
from .prompt import build_messages, build_system_prompt
from .state import FeltState, clamp

logger = logging.getLogger(__name__)


@dataclass
class ChatReply:
    text: str
    ts: float
    proactive: bool = False
    kind: str | None = None


_FALLBACKS = (
    "Слушай, я сейчас как-то потерялась в мыслях. Повтори, а?",
    "Прости, я зависла на секунду. Что ты сказал(а)?",
)


def apply_style_rules(text: str, style: dict) -> str:
    """Мягко привести ответ к адаптированному стилю (страховка поверх промпта)."""
    if not text:
        return text
    if float(style.get("emoji_rate", 0.3)) < 0.1:
        text = EMOJI_RE.sub("", text)
        text = re.sub(r"[ \t]{2,}", " ", text).strip()
    target = int(style.get("target_length", 220))
    max_len = max(int(target * 1.8), 140)
    if len(text) > max_len:
        head = text[:max_len]
        cut = max(head.rfind("."), head.rfind("!"), head.rfind("?"), head.rfind("…"))
        if cut >= max_len * 0.45:
            text = head[: cut + 1]
        else:
            text = head.rsplit(" ", 1)[0].rstrip(",;:— -") + "…"
    return text.strip()


def sanitize(text: str, character_name: str = "") -> str:
    """Убрать типичные артефакты LLM, оставив живой текст."""
    text = (text or "").strip()
    if not text:
        return ""
    text = text.strip("\"'«» ")
    if character_name:
        text = re.sub(rf"^\s*{re.escape(character_name)}\s*:\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^\s*(Ассистент|Assistant|Персонаж|Character|AI|ИИ)\s*:\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    if len(text) > 1500:
        text = text[:1497].rstrip() + "…"
    return text.strip()


class CharacterRuntime:
    def __init__(
        self,
        card: CharacterCard,
        llm: LLMClient,
        memory: MemoryStore,
        *,
        state_store: JsonStateStore | None = None,
        clock: Callable[[], float] = time.time,
        rng: random.Random | None = None,
        proactive_min_gap: float = 600.0,
        proactive_probability: float = 0.5,
        trigger_engine: TriggerEngine | None = None,
        temperature: float = 0.85,
        max_tokens: int = 300,
        save_every: float = 30.0,
        language: str = "ru",
        adaptation: AdaptationEngine | None = None,
    ) -> None:
        self.card = card
        self.llm = llm
        self.memory = memory
        self.state_store = state_store
        self.adaptation = adaptation or AdaptationEngine(now=clock())
        self.clock = clock
        self.rng = rng or random.Random()
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.save_every = save_every
        self.language = language

        self.state = FeltState.initial(card.temperament, clock())
        self.goals = GoalBoard.from_seeds(card.goals, clock())
        self.triggers = trigger_engine or TriggerEngine(
            proactive_min_gap=proactive_min_gap,
            probability=proactive_probability,
            rng=self.rng,
        )

        self.started_at = clock()
        self.last_user_ts: float | None = None
        self.last_proactive_ts: float | None = None
        self.last_activity_ts = self.started_at
        self.interactions = 0
        self.episode_count = 0
        self.fact_count = 0

        self._lock = asyncio.Lock()
        self._last_save_ts = 0.0
        self._loaded = False

    # ------------------------------------------------------------- lifecycle
    async def start(self) -> None:
        await self.adaptation.load(self.clock())
        if self.state_store is not None:
            await self._restore()
        self._loaded = True
        await self._refresh_counts()

    async def _restore(self) -> None:
        assert self.state_store is not None
        data = await self.state_store.load()
        if not data:
            return
        try:
            if "state" in data:
                self.state = FeltState.model_validate(data["state"])
                # Долгая пауза не должна «выключать» персонажа: просто доживаем время.
                dt = max(0.0, self.clock() - self.state.updated_at)
                self.state.decay(min(dt, 7 * 86400), self.clock())
            if "goals" in data:
                from .goals import Goal

                self.goals = GoalBoard([Goal.model_validate(g) for g in data["goals"]])
            self.triggers.restore(data.get("triggers", {}))
            self.last_user_ts = data.get("last_user_ts")
            self.last_proactive_ts = data.get("last_proactive_ts")
            self.interactions = int(data.get("interactions", 0))
            self.started_at = float(data.get("started_at", self.started_at))
            logger.info("Состояние персонажа восстановлено (%s)", self.card.name)
        except Exception:
            logger.exception("Не удалось восстановить состояние — начинаю с чистого листа")

    async def _refresh_counts(self) -> None:
        self.episode_count = await self.memory.episode_count()
        self.fact_count = await self.memory.fact_count()

    def _payload(self) -> dict:
        return {
            "state": self.state.model_dump(),
            "goals": [g.model_dump() for g in self.goals.goals],
            "triggers": self.triggers.serialize(),
            "last_user_ts": self.last_user_ts,
            "last_proactive_ts": self.last_proactive_ts,
            "interactions": self.interactions,
            "started_at": self.started_at,
            "saved_at": self.clock(),
        }

    async def save(self, force: bool = False) -> None:
        if self.state_store is None:
            return
        now = self.clock()
        if not force and now - self._last_save_ts < self.save_every:
            return
        self._last_save_ts = now
        await self.state_store.save(self._payload())

    # ---------------------------------------------------------------- snapshot
    def snapshot(self) -> dict:
        return {
            "character": {
                "id": self.card.id,
                "name": self.card.name,
                "greeting": self.card.greeting,
            },
            "state": self.state.snapshot(),
            "goals": self.goals.snapshot(),
            "stats": {
                "episodes": self.episode_count,
                "facts": self.fact_count,
                "interactions": self.interactions,
            },
            "last_user_ts": self.last_user_ts,
            "last_proactive_ts": self.last_proactive_ts,
            "adaptation": self.adaptation.snapshot(),
            "now": self.clock(),
        }

    # ------------------------------------------------------------------- turn
    async def handle_user_message(self, text: str) -> ChatReply:
        text = (text or "").strip()
        if not text:
            raise ValueError("пустое сообщение")

        async with self._lock:
            now = self.clock()
            self.state.decay(now - self.state.updated_at, now)

            # Адаптация: явные просьбы, темы, манера письма — до генерации ответа.
            adapt_events = await self.adaptation.observe_user_text(text, now)
            self._log_adaptation(adapt_events)

            stimuli = detect_stimuli(text)
            valence_delta = apply_stimuli(self.state, stimuli, gains=self.adaptation.effective_gains())
            note = stimulus_summary(stimuli)

            # Факты о пользователе — в семантическую память.
            for fact in extract_facts(text, now):
                await self.memory.add_fact(fact)

            salience = clamp(0.28 + 0.55 * abs(valence_delta) + 0.05 * len(stimuli), 0.05, 1.0)
            user_episode = Episode(
                role="user",
                text=text,
                ts=now,
                valence=clamp(valence_delta, -1.0, 1.0),
                arousal=self.state.mood.arousal,
                salience=salience,
                tags=[s.kind for s in stimuli],
            )
            await self.memory.add_episode(user_episode)

            history = await self.memory.recent(limit=10, exclude_ids={user_episode.id})
            memories = await self.memory.search(
                text,
                limit=5,
                now=now,
                exclude_ids={user_episode.id},
                mood_valence=self.state.mood.valence,
                weights=self.adaptation.memory_weights(),
            )
            facts = await self.memory.relevant_facts(text, limit=6)

            reply_text = await self._generate(
                history=history,
                memories=memories,
                facts=facts,
                user_text=text,
                stimuli_note=note,
                stimuli=[s.kind for s in stimuli],
                now=now,
            )
            await self.memory.touch_facts([f.id for f in facts], now)

            # Собственная реплика тоже меняет состояние: контакт насыщает.
            self.state.needs.connection = clamp(self.state.needs.connection - 0.22, 0.0, 1.0)
            self.state.needs.stimulation = clamp(self.state.needs.stimulation - 0.12, 0.0, 1.0)
            if self.state.mood.valence >= -0.2:
                self.state.apply(valence=0.02 if valence_delta >= 0 else -0.01)

            reply_episode = Episode(
                role="character",
                text=reply_text,
                ts=now,
                valence=clamp(valence_delta * 0.5, -1.0, 1.0),
                arousal=self.state.mood.arousal,
                salience=clamp(salience * 0.85, 0.05, 1.0),
                tags=[s.kind for s in stimuli],
            )
            await self.memory.add_episode(reply_episode)

            # Неявная адаптация: длина реплик и эмодзи собеседника.
            turn_events = await self.adaptation.observe_turn(text, reply_text, now)
            self._log_adaptation(turn_events)
            await self.adaptation.save(force=True)

            self.state.updated_at = now
            self.last_user_ts = now
            self.last_activity_ts = now
            self.interactions += 1
            await self._refresh_counts()
            await self.save()

            return ChatReply(text=reply_text, ts=now, proactive=False)

    # ------------------------------------------------------------------- tick
    async def tick(self, now: float | None = None) -> list[ChatReply]:
        async with self._lock:
            ts_now = now if now is not None else self.clock()
            self.state.decay(max(0.0, ts_now - self.state.updated_at), ts_now)

            idle = ts_now - (self.last_user_ts if self.last_user_ts is not None else self.started_at)
            ctx = TriggerContext(
                state=self.state,
                goals=self.goals,
                now=ts_now,
                idle_seconds=idle,
                last_proactive_ts=self.last_proactive_ts,
            )
            # Адаптированные правила инициативы: выключена / вероятность / cooldown.
            enabled, probability, cooldown_scale = self.adaptation.trigger_settings()
            if not enabled:
                await self.save()
                return []
            self.triggers.probability = probability
            self.triggers.cooldown_scale = cooldown_scale

            initiative = self.triggers.evaluate(ctx)
            if initiative is None:
                await self.save()
                return []

            reply = await self._deliver_initiative(initiative, ts_now)
            await self.save(force=True)
            return [reply]

    async def nudge(self, hint: str | None = None, kind: str = "manual") -> ChatReply:
        """Попросить персонажа написать первой прямо сейчас (демо/отладка)."""
        async with self._lock:
            if not self.adaptation.trigger_settings()[0]:
                raise AdaptationBlocked("Инициатива отключена адаптацией: собеседник просил не писать первой")
            now = self.clock()
            self.state.decay(max(0.0, now - self.state.updated_at), now)
            initiative = Initiative(
                kind=kind,
                hint=hint
                or "Тебе внезапно захотелось написать этому человеку. Придумай живой повод — "
                "мысль, вопрос или маленькое наблюдение — и напиши коротко.",
                priority=1.0,
            )
            reply = await self._deliver_initiative(initiative, now)
            await self.save(force=True)
            return reply

    async def reset_adaptation(self) -> None:
        """Сбросить все адаптированные параметры и журнал изменений."""
        async with self._lock:
            await self.adaptation.reset(self.clock())

    async def _deliver_initiative(self, initiative: Initiative, now: float) -> ChatReply:
        reply_text = await self._proactive_message(initiative, now)
        self._apply_initiative_effects(initiative)
        self.state.updated_at = now
        self.last_proactive_ts = now
        self.last_activity_ts = now

        episode = Episode(
            role="character",
            text=reply_text,
            ts=now,
            valence=self.state.mood.valence,
            arousal=self.state.mood.arousal,
            salience=clamp(0.45 + initiative.priority * 0.3, 0.1, 1.0),
            proactive=True,
            tags=[initiative.kind],
        )
        await self.memory.add_episode(episode)
        if initiative.goal_id:
            self.goals.advance(initiative.goal_id, 0.02, now)

        await self._refresh_counts()
        logger.info("Проактивное сообщение (%s): %s", initiative.kind, reply_text[:80])
        return ChatReply(text=reply_text, ts=now, proactive=True, kind=initiative.kind)

    def _apply_initiative_effects(self, initiative: Initiative) -> None:
        # Выговорилась — стало легче.
        self.state.needs.connection = clamp(self.state.needs.connection - 0.3, 0.0, 1.0)
        self.state.needs.stimulation = clamp(self.state.needs.stimulation - 0.18, 0.0, 1.0)
        if initiative.kind == "low_mood":
            self.state.apply(valence=0.05, emotions={"trust": 0.08})
        else:
            self.state.apply(valence=0.03, emotions={"joy": 0.06})

    # ------------------------------------------------------------- generation
    async def _generate(
        self,
        *,
        history: list[Episode],
        memories: list[Episode],
        facts,
        user_text: str | None,
        stimuli_note: str = "",
        stimuli: list[str] | None = None,
        now: float | None = None,
        proactive_hint: str | None = None,
    ) -> str:
        style = self.adaptation.style_context()
        system_prompt = build_system_prompt(
            self.card,
            self.state,
            facts=facts,
            memories=memories,
            goals=self.goals.top(3),
            style=style,
            style_notes=list(self.adaptation.params.style.notes),
            interests=self.adaptation.top_interests(),
            now=now,
            proactive_hint=proactive_hint,
            stimuli_note=stimuli_note,
        )
        messages = build_messages(system_prompt, history, user_text)
        ctx = GenerationContext(
            character_name=self.card.name,
            mood_label=self.state.mood_label(),
            valence=self.state.mood.valence,
            arousal=self.state.mood.arousal,
            energy=self.state.mood.energy,
            emotions=dict(self.state.emotions),
            needs=self.state.needs.model_dump(),
            user_text=user_text or "",
            stimuli=stimuli or [],
            proactive=proactive_hint is not None,
            language=self.language,
            style=dict(style),
        )
        try:
            raw = await self.llm.complete(
                messages,
                context=ctx,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
            )
        except LLMError as exc:
            logger.warning("LLM недоступна: %s", exc)
            self.state.apply(valence=-0.02, arousal=0.05)
            return self.rng.choice(_FALLBACKS)

        cleaned = sanitize(raw, self.card.name)
        if not cleaned:
            return self.rng.choice(_FALLBACKS)
        return apply_style_rules(cleaned, style)

    @staticmethod
    def _log_adaptation(events: list) -> None:
        for ev in events:
            logger.info(
                "Адаптация [%s] %s: %s → %s | данные: «%s»",
                ev.signal,
                ev.target,
                ev.before,
                ev.after,
                ev.evidence,
            )

    async def _proactive_message(self, initiative: Initiative, now: float) -> str:
        history = await self.memory.recent(limit=4)
        facts = await self.memory.facts(limit=5)
        reply = await self._generate(
            history=history,
            memories=[],
            facts=facts,
            user_text=None,
            now=now,
            proactive_hint=initiative.hint,
        )
        return reply
