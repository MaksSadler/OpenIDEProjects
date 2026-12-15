"""Адаптация персонажа к собеседнику без переобучения модели.

Меняются числовые параметры и правила, а не веса LLM:
* `appraisal_gain` — сила эмоциональной реакции на виды стимулов;
* `memory_weights` — веса факторов поиска воспоминаний;
* `style` — длина ответов, частота эмодзи и вопросов;
* `triggers` — включена ли инициатива, вероятность и масштаб cooldown'ов;
* `interests` — темы, к которым собеседник возвращается;
* `expressiveness` — экспрессивность собеседника (калибрует силу реакций).

Каждое изменение фиксируется в журнале `AdaptationEvent` с доказательством —
фрагментом реплики, из-за которой поведение изменилось.
"""

from __future__ import annotations

import asyncio
import re
import time
import uuid
from collections import Counter
from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, Field, field_validator

from .affect import APPRAISALS
from .memory import DEFAULT_MEMORY_WEIGHTS, tokenize
from .persistence import JsonStateStore
from .state import clamp

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")

# --------------------------------------------------------------------- limits
LIMITS: dict[str, tuple[float, float]] = {
    "appraisal_gain": (0.4, 1.8),
    "weight": (0.03, 0.75),
    "target_length": (60, 480),
    "emoji_rate": (0.0, 0.8),
    "question_rate": (0.0, 0.9),
    "trigger_probability": (0.1, 0.95),
    "cooldown_scale": (0.5, 2.5),
    "expressiveness": (0.0, 1.0),
}

MAX_EVENTS = 200
INTEREST_PROMPT_THRESHOLD = 2.0
MAX_INTERESTS = 30

DEFAULT_STYLE_TARGET = 220
DEFAULT_EMOJI_RATE = 0.3
DEFAULT_QUESTION_RATE = 0.5
DEFAULT_AVG_USER_LEN = 80.0

EXPR_BUCKET_RU = {"low": "сдержанный", "mid": "средний", "high": "экспрессивный"}


# --------------------------------------------------------------------- models
class MemoryWeights(BaseModel):
    relevance: float = DEFAULT_MEMORY_WEIGHTS["relevance"]
    recency: float = DEFAULT_MEMORY_WEIGHTS["recency"]
    salience: float = DEFAULT_MEMORY_WEIGHTS["salience"]
    congruence: float = DEFAULT_MEMORY_WEIGHTS["congruence"]

    @field_validator("*")
    @classmethod
    def _bounds(cls, v: float) -> float:
        return clamp(v, *LIMITS["weight"])


class StyleParams(BaseModel):
    target_length: int = DEFAULT_STYLE_TARGET
    emoji_rate: float = DEFAULT_EMOJI_RATE
    question_rate: float = DEFAULT_QUESTION_RATE
    avg_user_len: float = DEFAULT_AVG_USER_LEN
    notes: list[str] = Field(default_factory=list)
    length_pinned: bool = False
    emoji_pinned: bool = False
    questions_pinned: bool = False

    @field_validator("target_length")
    @classmethod
    def _length_bounds(cls, v: int) -> int:
        lo, hi = LIMITS["target_length"]
        return int(clamp(v, lo, hi))

    @field_validator("emoji_rate")
    @classmethod
    def _emoji_bounds(cls, v: float) -> float:
        return clamp(v, *LIMITS["emoji_rate"])

    @field_validator("question_rate")
    @classmethod
    def _question_bounds(cls, v: float) -> float:
        return clamp(v, *LIMITS["question_rate"])


class TriggerParams(BaseModel):
    enabled: bool = True
    probability: float = 0.5
    cooldown_scale: float = 1.0

    @field_validator("probability")
    @classmethod
    def _prob_bounds(cls, v: float) -> float:
        return clamp(v, *LIMITS["trigger_probability"])

    @field_validator("cooldown_scale")
    @classmethod
    def _cool_bounds(cls, v: float) -> float:
        return clamp(v, *LIMITS["cooldown_scale"])


class AdaptationParams(BaseModel):
    version: int = 1
    appraisal_gain: dict[str, float] = Field(
        default_factory=lambda: {kind: 1.0 for kind in APPRAISALS}
    )
    memory_weights: MemoryWeights = Field(default_factory=MemoryWeights)
    style: StyleParams = Field(default_factory=StyleParams)
    triggers: TriggerParams = Field(default_factory=TriggerParams)
    interests: dict[str, float] = Field(default_factory=dict)
    expressiveness: float = 0.5
    expr_bucket: str = "mid"
    updated_at: float = 0.0

    @field_validator("appraisal_gain")
    @classmethod
    def _gain_bounds(cls, v: dict[str, float]) -> dict[str, float]:
        lo, hi = LIMITS["appraisal_gain"]
        merged = {kind: 1.0 for kind in APPRAISALS}
        for kind, val in v.items():
            if kind in merged:
                merged[kind] = clamp(float(val), lo, hi)
        return merged


class AdaptationEvent(BaseModel):
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:10])
    ts: float
    signal: str
    label: str
    target: str
    before: Any = None
    after: Any = None
    evidence: str = ""
    note: str = ""


# -------------------------------------------------------------- feedback rules
@dataclass(frozen=True)
class _Rule:
    signal: str
    pattern: re.Pattern[str]
    label: str


_RULES: tuple[_Rule, ...] = (
    _Rule(
        "proactive_off",
        re.compile(
            r"\b(?:не\s+(?:пиши|надо\s+писать|нужно\s+писать)\s+(?:мне\s+)?перв(?:ой|ым)|"
            r"не\s+инициируй|прекрати\s+писать\s+перв(?:ой|ым)|не\s+беспокой\s+меня)\b"
        ),
        "просьба не писать первой",
    ),
    _Rule(
        "proactive_on",
        re.compile(
            r"\b(?:(?:можешь|можно|разрешаю|пожалуйста)\s+писать\s+перв(?:ой|ым)|"
            r"(?:ты\s+)?можешь\s+писать\s+(?:мне\s+)?сам(?:а|)|"
            r"(?:сама\s+)?пиши\s+перв(?:ой|ым)|инициируй\s+разговор)\b"
        ),
        "разрешение писать первой",
    ),
    _Rule(
        "length_down",
        re.compile(
            r"(?:\b(?:говори|пиши|отвечай|рассказывай)\s+(?:по)?короче\b|\bпокороче\b|"
            r"\bслишком\s+длинн|не\s+так\s+подробно|поменьше\s+текста|меньше\s+текста)"
        ),
        "просьба отвечать короче",
    ),
    _Rule(
        "length_up",
        re.compile(
            r"(?:\b(?:говори|пиши|отвечай|рассказывай|расскажи)\s+(?:по)?подробнее\b|\bпоподробнее\b|"
            r"больше\s+деталей|побольше\s+деталей|не\s+будь\s+такой\s+краткой|"
            r"слишком\s+коротко|разверни)"
        ),
        "просьба отвечать подробнее",
    ),
    _Rule(
        "questions_down",
        re.compile(
            r"(?:меньше\s+вопросов|не\s+задавай\s+(?:мне\s+)?(?:столько\s+)?вопрос|"
            r"хватит\s+вопросов|не\s+спрашивай\s+(?:меня\s+)?(?:столько|так\s+много))"
        ),
        "просьба задавать меньше вопросов",
    ),
    _Rule(
        "questions_up",
        re.compile(
            r"(?:(?:задавай|спрашивай)\s+(?:мне\s+)?(?:больше\s+)?вопрос|"
            r"спрашивай\s+меня|хочу,\s*чтобы\s+ты\s+спрашивал)"
        ),
        "просьба задавать больше вопросов",
    ),
    _Rule(
        "emoji_down",
        re.compile(
            r"(?:без\s+(?:эмодзи|смайлик)|не\s+(?:ставь|используй|добавляй)\s+(?:эмодзи|смайлик)|"
            r"меньше\s+(?:эмодзи|смайликов))"
        ),
        "просьба не использовать эмодзи",
    ),
    _Rule(
        "emoji_up",
        re.compile(
            r"(?:(?:можешь|можно|добавляй)\s+(?:ставить\s+)?(?:эмодзи|смайлик)|"
            r"больше\s+(?:эмодзи|смайликов))"
        ),
        "просьба использовать эмодзи",
    ),
    _Rule(
        "memory_boost",
        re.compile(
            r"(?:ты\s+забываешь|не\s+забывай|ты\s+меня\s+не\s+помнишь|мы\s+же\s+говорили|"
            r"вспомни,?\s+что)"
        ),
        "просьба лучше помнить",
    ),
    _Rule(
        "memory_reduce",
        re.compile(r"(?:не\s+вспоминай|не\s+возвращайся\s+к\s+прошл|живи\s+настоящим|меньше\s+вспоминай)"),
        "просьба реже возвращаться к прошлому",
    ),
    _Rule(
        "less_frequent",
        re.compile(r"(?:не\s+пиши\s+так\s+часто|пиши\s+реже|слишком\s+часто\s+пишешь)"),
        "просьба писать реже",
    ),
    _Rule(
        "more_frequent",
        re.compile(r"(?:\bпиши\s+чаще\b|\bчаще\s+пиши\b|\bможно\s+чаще\b)"),
        "просьба писать чаще",
    ),
    _Rule(
        "softer",
        re.compile(r"(?:будь\s+(?:со\s+мной\s+)?(?:мягче|нежнее)|помягче\s+со\s+мной|не\s+будь\s+такой\s+резкой)"),
        "просьба быть мягче",
    ),
    _Rule(
        "direct",
        re.compile(r"(?:говори\s+прямо|не\s+юли|без\s+намёков|без\s+намеков)"),
        "просьба говорить прямее",
    ),
)

# «не пиши первой» не должно одновременно включать инициативу.
_NEGATED_BEFORE_RE = re.compile(r"(?:^|\s)(?:не|никогда\s+не|больше\s+не)\s*$")


def _normalize(text: str) -> str:
    text = text.lower().replace("ё", "е")
    return re.sub(r"\s+", " ", text).strip()


def detect_feedback(text: str) -> list[str]:
    """Явные сигналы: пользователь словами просит изменить поведение."""
    norm = _normalize(text)
    found: list[str] = []
    for rule in _RULES:
        m = rule.pattern.search(norm)
        if not m:
            continue
        if rule.signal in {"proactive_on", "length_up", "emoji_up", "questions_up", "more_frequent"}:
            prefix = norm[: m.start()]
            if _NEGATED_BEFORE_RE.search(prefix):
                continue
        if rule.signal not in found:
            found.append(rule.signal)
    return found


def _snippet(text: str, limit: int = 90) -> str:
    clean = re.sub(r"\s+", " ", (text or "").strip())
    return clean if len(clean) <= limit else clean[: limit - 1].rstrip() + "…"


def _round(v: float) -> float:
    return round(float(v), 3)


def _normalize_weights(weights: dict[str, float]) -> dict[str, float]:
    lo, hi = LIMITS["weight"]
    cleaned = {k: clamp(float(weights.get(k, 0.0)), lo, hi) for k in DEFAULT_MEMORY_WEIGHTS}
    total = sum(cleaned.values()) or 1.0
    return {k: _round(v / total) for k, v in cleaned.items()}


def _expressive_score(text: str) -> float:
    """0..1: насколько эмоционально пишет собеседник (капс, «!», эмодзи, длина)."""
    letters = re.findall(r"[A-Za-zА-Яа-яЁё]", text)
    if not letters:
        return 0.0
    caps = sum(1 for ch in letters if ch.isupper() and ch != "Ё")
    caps_ratio = caps / len(letters)
    exclam = min(1.0, len(re.findall(r"[!?]", text)) / 3.0)
    emoji = 1.0 if EMOJI_RE.search(text) else 0.0
    volume = min(1.0, len(text) / 220.0)
    score = 0.4 * exclam + 0.3 * emoji + 0.2 * min(1.0, caps_ratio * 4.0) + 0.1 * volume
    return round(clamp(score, 0.0, 1.0), 3)


def _expr_bucket(value: float) -> str:
    if value < 0.35:
        return "low"
    if value > 0.65:
        return "high"
    return "mid"


class AdaptationBlocked(RuntimeError):
    """Действие запрещено адаптированным правилом (например, инициатива отключена)."""


# --------------------------------------------------------------------- engine
class AdaptationEngine:
    def __init__(
        self,
        store: JsonStateStore | None = None,
        *,
        now: float | None = None,
        save_every: float = 15.0,
    ) -> None:
        self.store = store
        self.params = AdaptationParams(updated_at=now if now is not None else time.time())
        self.events: list[AdaptationEvent] = []
        self._lock = asyncio.Lock()
        self._last_save_ts = 0.0
        self._save_every = save_every

    # ------------------------------------------------------------ persistence
    async def load(self, now: float) -> None:
        if self.store is None:
            return
        raw = await self.store.load()
        if not raw:
            return
        try:
            params = AdaptationParams.model_validate(raw.get("params", {}))
            events = [AdaptationEvent.model_validate(e) for e in raw.get("events", [])]
            params.memory_weights = MemoryWeights(**_normalize_weights(params.memory_weights.model_dump()))
            self.params = params
            self.events = events[-MAX_EVENTS:]
        except Exception:
            self.params = AdaptationParams(updated_at=now)
            self.events = []

    async def save(self, force: bool = False) -> None:
        if self.store is None:
            return
        now = time.time()
        if not force and now - self._last_save_ts < self._save_every:
            return
        self._last_save_ts = now
        await self.store.save(
            {
                "params": self.params.model_dump(),
                "events": [e.model_dump() for e in self.events],
            }
        )

    async def reset(self, now: float | None = None) -> None:
        """Вернуть параметры к исходным и очистить журнал изменений."""
        async with self._lock:
            ts = now if now is not None else time.time()
            self.params = AdaptationParams(updated_at=ts)
            self.events = []
            await self.save(force=True)

    # ---------------------------------------------------------------- helpers
    def _add_event(
        self,
        now: float,
        *,
        signal: str,
        label: str,
        target: str,
        before: Any,
        after: Any,
        evidence: str,
        note: str = "",
    ) -> AdaptationEvent:
        event = AdaptationEvent(
            ts=now,
            signal=signal,
            label=label,
            target=target,
            before=before,
            after=after,
            evidence=_snippet(evidence),
            note=note,
        )
        self.events.append(event)
        if len(self.events) > MAX_EVENTS:
            self.events = self.events[-MAX_EVENTS:]
        return event

    # ------------------------------------------------------ explicit feedback
    async def observe_user_text(self, text: str, now: float) -> list[AdaptationEvent]:
        """Явные просьбы + темы + экспрессивность. Вызывается до генерации ответа."""
        async with self._lock:
            events: list[AdaptationEvent] = []
            signals = detect_feedback(text)
            for signal in signals:
                event = self._apply_feedback(signal, text, now)
                if event is not None:
                    events.append(event)
            # Команды-просьбы («говори короче») — не тема разговора.
            if not signals:
                events.extend(self._update_interests(text, now))
            events.extend(self._update_expressiveness(text, now))
            self.params.updated_at = now
            return events

    def _apply_feedback(self, signal: str, text: str, now: float) -> AdaptationEvent | None:
        p = self.params
        st = p.style
        label = next((r.label for r in _RULES if r.signal == signal), signal)

        if signal == "length_down":
            before = st.target_length
            st.target_length = int(clamp(before * 0.72, *LIMITS["target_length"]))
            st.length_pinned = True
            return self._add_event(now, signal=signal, label=label, target="длина ответа",
                                   before=before, after=st.target_length, evidence=text)
        if signal == "length_up":
            before = st.target_length
            st.target_length = int(clamp(before * 1.35 + 10, *LIMITS["target_length"]))
            st.length_pinned = True
            return self._add_event(now, signal=signal, label=label, target="длина ответа",
                                   before=before, after=st.target_length, evidence=text)
        if signal == "questions_down":
            before = st.question_rate
            st.question_rate = _round(clamp(before * 0.55, *LIMITS["question_rate"]))
            st.questions_pinned = True
            return self._add_event(now, signal=signal, label=label, target="частота вопросов",
                                   before=before, after=st.question_rate, evidence=text)
        if signal == "questions_up":
            before = st.question_rate
            st.question_rate = _round(clamp(before * 1.4 + 0.1, *LIMITS["question_rate"]))
            st.questions_pinned = True
            return self._add_event(now, signal=signal, label=label, target="частота вопросов",
                                   before=before, after=st.question_rate, evidence=text)
        if signal == "emoji_down":
            before = st.emoji_rate
            st.emoji_rate = _round(clamp(0.0, *LIMITS["emoji_rate"]))
            st.emoji_pinned = True
            return self._add_event(now, signal=signal, label=label, target="эмодзи в ответах",
                                   before=before, after=st.emoji_rate, evidence=text)
        if signal == "emoji_up":
            before = st.emoji_rate
            st.emoji_rate = _round(clamp(max(before * 2.0, 0.45), *LIMITS["emoji_rate"]))
            st.emoji_pinned = True
            return self._add_event(now, signal=signal, label=label, target="эмодзи в ответах",
                                   before=before, after=st.emoji_rate, evidence=text)
        if signal == "proactive_off":
            before = p.triggers.enabled
            p.triggers.enabled = False
            return self._add_event(now, signal=signal, label=label, target="инициатива",
                                   before=before, after=False, evidence=text)
        if signal == "proactive_on":
            before = p.triggers.enabled
            p.triggers.enabled = True
            return self._add_event(now, signal=signal, label=label, target="инициатива",
                                   before=before, after=True, evidence=text)
        if signal == "less_frequent":
            before_ts = p.triggers.model_dump()
            p.triggers.probability = _round(clamp(p.triggers.probability * 0.6, *LIMITS["trigger_probability"]))
            p.triggers.cooldown_scale = _round(clamp(p.triggers.cooldown_scale * 1.25, *LIMITS["cooldown_scale"]))
            return self._add_event(now, signal=signal, label=label, target="частота инициативы",
                                   before=before_ts, after=p.triggers.model_dump(), evidence=text)
        if signal == "more_frequent":
            before_ts = p.triggers.model_dump()
            p.triggers.probability = _round(clamp(p.triggers.probability * 1.5 + 0.05, *LIMITS["trigger_probability"]))
            p.triggers.cooldown_scale = _round(clamp(p.triggers.cooldown_scale * 0.8, *LIMITS["cooldown_scale"]))
            return self._add_event(now, signal=signal, label=label, target="частота инициативы",
                                   before=before_ts, after=p.triggers.model_dump(), evidence=text)
        if signal in {"memory_boost", "memory_reduce"}:
            before = p.memory_weights.model_dump()
            raw = dict(before)
            if signal == "memory_boost":
                raw["relevance"] += 0.10
                raw["salience"] += 0.02
                raw["recency"] -= 0.02
            else:
                raw["relevance"] -= 0.08
                raw["recency"] += 0.08
            p.memory_weights = MemoryWeights(**_normalize_weights(raw))
            return self._add_event(now, signal=signal, label=label, target="веса поиска памяти",
                                   before=before, after=p.memory_weights.model_dump(), evidence=text)
        if signal in {"softer", "direct"}:
            note = "мягче" if signal == "softer" else "прямее"
            if note in st.notes:
                return None
            st.notes = (st.notes + [note])[-6:]
            return self._add_event(now, signal=signal, label=label, target="тон",
                                   before="", after=note, evidence=text)
        return None

    # ------------------------------------------------------------ implicit data
    def _update_interests(self, text: str, now: float) -> list[AdaptationEvent]:
        events: list[AdaptationEvent] = []
        counts = Counter(tokenize(text))
        if not counts:
            return events
        for token, count in counts.most_common(6):
            if len(token) < 4:
                continue
            before = self.params.interests.get(token, 0.0)
            after = _round(min(6.0, before + 0.5 * min(count, 2)))
            self.params.interests[token] = after
            if before < INTEREST_PROMPT_THRESHOLD <= after:
                events.append(
                    self._add_event(
                        now,
                        signal="interest",
                        label="тема, к которой возвращается собеседник",
                        target=f"интерес «{token}»",
                        before=before,
                        after=after,
                        evidence=text,
                        note="тема попадает в промпт и учитывается в инициативах",
                    )
                )
        if len(self.params.interests) > MAX_INTERESTS:
            top = sorted(self.params.interests.items(), key=lambda p: p[1], reverse=True)[:MAX_INTERESTS]
            self.params.interests = dict(top)
        return events

    def _update_expressiveness(self, text: str, now: float) -> list[AdaptationEvent]:
        events: list[AdaptationEvent] = []
        before_bucket = self.params.expr_bucket
        score = _expressive_score(text)
        before = self.params.expressiveness
        after = _round(clamp(0.9 * before + 0.1 * score, *LIMITS["expressiveness"]))
        self.params.expressiveness = after
        bucket = _expr_bucket(after)
        if bucket != before_bucket:
            self.params.expr_bucket = bucket
            events.append(
                self._add_event(
                    now,
                    signal="expressiveness",
                    label="калибровка силы реакций по манере письма",
                    target="экспрессивность собеседника",
                    before=EXPR_BUCKET_RU.get(before_bucket, before_bucket),
                    after=EXPR_BUCKET_RU.get(bucket, bucket),
                    evidence=text,
                    note="чем экспрессивнее собеседник, тем сдержаннее реакция на его жесты",
                )
            )
        return events

    async def observe_turn(self, user_text: str, reply_text: str, now: float) -> list[AdaptationEvent]:
        """Неявные сигналы после ответа: длина реплик и эмодзи собеседника."""
        async with self._lock:
            events: list[AdaptationEvent] = []
            st = self.params.style

            # 1. Средняя длина реплик → целевая длина ответа (пока не закреплена просьбой).
            st.avg_user_len = _round(0.9 * st.avg_user_len + 0.1 * len(user_text))
            if not st.length_pinned:
                desired = int(clamp(round(st.avg_user_len * 2.2), *LIMITS["target_length"]))
                old = st.target_length
                diff = desired - old
                if abs(diff) >= 12:
                    new = int(clamp(old + round(diff * 0.25), *LIMITS["target_length"]))
                    if new != old:
                        st.target_length = new
                        if abs(diff) >= 30:
                            events.append(
                                self._add_event(
                                    now,
                                    signal="implicit_length",
                                    label="подстройка длины под манеру собеседника",
                                    target="длина ответа",
                                    before=old,
                                    after=new,
                                    evidence=user_text,
                                    note=f"средняя длина реплик собеседника ≈ {round(st.avg_user_len)} симв.",
                                )
                            )

            # 2. Эмодзи: если собеседник ими пользуется — персонаж начинает тоже.
            if not st.emoji_pinned:
                old = st.emoji_rate
                has_emoji = bool(EMOJI_RE.search(user_text))
                new = clamp(old + (0.05 if has_emoji else -0.03), *LIMITS["emoji_rate"])
                new = _round(new)
                st.emoji_rate = new
                if round(old * 10) != round(new * 10):
                    events.append(
                        self._add_event(
                            now,
                            signal="implicit_emoji",
                            label="подстройка эмодзи под собеседника",
                            target="эмодзи в ответах",
                            before=old,
                            after=new,
                            evidence=user_text,
                        )
                    )

            self.params.updated_at = now
            return events

    # ------------------------------------------------------------ read helpers
    def effective_gains(self) -> dict[str, float]:
        """Итоговые множители аппрейзала: базовые × калибровка экспрессивности."""
        scale = clamp(1.25 - 0.7 * self.params.expressiveness, 0.75, 1.25)
        lo, hi = LIMITS["appraisal_gain"]
        return {k: round(clamp(v * scale, lo, hi), 3) for k, v in self.params.appraisal_gain.items()}

    def memory_weights(self) -> dict[str, float]:
        return self.params.memory_weights.model_dump()

    def style_context(self) -> dict:
        st = self.params.style
        return {
            "target_length": st.target_length,
            "emoji_rate": st.emoji_rate,
            "question_rate": st.question_rate,
        }

    def trigger_settings(self) -> tuple[bool, float, float]:
        t = self.params.triggers
        return t.enabled, t.probability, t.cooldown_scale

    def top_interests(self, limit: int = 5, threshold: float = INTEREST_PROMPT_THRESHOLD) -> list[str]:
        items = [(k, v) for k, v in self.params.interests.items() if v >= threshold]
        items.sort(key=lambda p: p[1], reverse=True)
        return [k for k, _ in items[:limit]]

    def snapshot(self, events_limit: int = 8) -> dict:
        p = self.params
        return {
            "style": self.style_context(),
            "triggers": p.triggers.model_dump(),
            "memory_weights": p.memory_weights.model_dump(),
            "expressiveness": p.expressiveness,
            "expr_bucket": p.expr_bucket,
            "interests": self.top_interests(),
            "notes": list(p.style.notes),
            "pins": {
                "length": p.style.length_pinned,
                "emoji": p.style.emoji_pinned,
                "questions": p.style.questions_pinned,
            },
            "events": [e.model_dump() for e in self.events[-events_limit:]][::-1],
            "events_total": len(self.events),
            "updated_at": p.updated_at,
        }
