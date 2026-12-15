"""Цели персонажа и проактивные триггеры.

Цели — то, чем персонаж живёт между разговорами (закончить зин, позвонить маме).
Триггеры — правила, которые решают: «а не написать ли первой?» — на основе
потребностей, настроения, целей и времени тишины.
"""

from __future__ import annotations

import random
import uuid
from dataclasses import dataclass, field
from typing import Protocol

from pydantic import BaseModel, Field

from .state import FeltState, clamp


# --------------------------------------------------------------------------- goals
class Goal(BaseModel):
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:8])
    title: str
    description: str = ""
    priority: float = 0.5
    progress: float = 0.0
    status: str = "active"  # active | done | paused
    created_at: float = 0.0
    last_advanced_at: float | None = None


class GoalSeed(BaseModel):
    title: str
    description: str = ""
    priority: float = 0.5


class GoalBoard:
    def __init__(self, goals: list[Goal] | None = None) -> None:
        self.goals: list[Goal] = goals or []

    @classmethod
    def from_seeds(cls, seeds: list[GoalSeed], now: float = 0.0) -> "GoalBoard":
        return cls(
            [
                Goal(title=s.title, description=s.description, priority=s.priority, created_at=now)
                for s in seeds
            ]
        )

    def active(self) -> list[Goal]:
        return [g for g in self.goals if g.status == "active"]

    def top(self, limit: int = 3) -> list[Goal]:
        return sorted(self.active(), key=lambda g: g.priority, reverse=True)[:limit]

    def get(self, goal_id: str) -> Goal | None:
        return next((g for g in self.goals if g.id == goal_id), None)

    def advance(self, goal_id: str, amount: float, now: float) -> Goal | None:
        goal = self.get(goal_id)
        if goal is None:
            return None
        goal.progress = clamp(goal.progress + amount, 0.0, 1.0)
        goal.last_advanced_at = now
        if goal.progress >= 1.0:
            goal.status = "done"
        return goal

    def most_stale(self, now: float, min_age: float = 3600.0) -> Goal | None:
        """Самая «заброшенная» активная цель (по давности продвижения)."""
        candidates = []
        for g in self.active():
            last = g.last_advanced_at if g.last_advanced_at is not None else g.created_at
            age = now - last
            if age >= min_age:
                candidates.append((g.priority * min(age / 86400.0, 3.0), g))
        if not candidates:
            return None
        candidates.sort(key=lambda p: p[0], reverse=True)
        return candidates[0][1]

    def snapshot(self, limit: int = 4) -> list[dict]:
        return [
            {
                "id": g.id,
                "title": g.title,
                "progress": round(g.progress, 2),
                "priority": round(g.priority, 2),
                "status": g.status,
            }
            for g in self.top(limit)
        ]


# ------------------------------------------------------------------------ triggers
@dataclass
class TriggerContext:
    state: FeltState
    goals: GoalBoard
    now: float
    idle_seconds: float
    last_proactive_ts: float | None


@dataclass
class Initiative:
    """Повод написать первой. `hint` — инструкция для LLM, не текст сообщения."""

    kind: str
    hint: str
    priority: float
    goal_id: str | None = None


class Trigger(Protocol):
    id: str
    cooldown: float
    idle_min: float

    def check(self, ctx: TriggerContext) -> Initiative | None: ...


@dataclass
class MissingYouTrigger:
    """Соскучилась: Connection вырос, а собеседника нет."""

    id: str = "missing_you"
    cooldown: float = 1800.0
    idle_min: float = 420.0
    threshold: float = 0.55

    def check(self, ctx: TriggerContext) -> Initiative | None:
        need = ctx.state.needs.connection
        if need < self.threshold:
            return None
        hint = (
            "Ты давно не общалась с собеседником и начинаешь скучать. Напиши первой — легко, "
            "без упрёков и без драмы: поделись маленькой мыслью или спроси, как у него дела. "
            "Не говори прямо «я соскучилась», если это звучит слишком в лоб."
        )
        return Initiative(kind=self.id, hint=hint, priority=0.45 + need * 0.5)


@dataclass
class CuriosityTrigger:
    """Стало скучно: хочется новой темы или впечатления."""

    id: str = "curiosity"
    cooldown: float = 2400.0
    idle_min: float = 600.0
    threshold: float = 0.62

    def check(self, ctx: TriggerContext) -> Initiative | None:
        need = ctx.state.needs.stimulation
        if need < self.threshold:
            return None
        hint = (
            "Тебе стало скучно и захотелось встряхнуться. Напиши первой с неожиданного угла: "
            "задай небанальный вопрос, поделись наблюдением или странной мыслью, которая "
            "пришла в голову. Никаких «чем занимаешься?»."
        )
        return Initiative(kind=self.id, hint=hint, priority=0.4 + need * 0.45)


@dataclass
class LowMoodTrigger:
    """Внутри тяжело: хочется разделить это с кем-то близким."""

    id: str = "low_mood"
    cooldown: float = 2700.0
    idle_min: float = 480.0
    valence_threshold: float = -0.32

    def check(self, ctx: TriggerContext) -> Initiative | None:
        v = ctx.state.mood.valence
        if v > self.valence_threshold:
            return None
        hint = (
            "У тебя сейчас тяжёлое настроение. Напиши первой — коротко и честно, что на душе "
            "не очень, может быть, через образ или мелкую бытовую деталь дня. Без требования "
            "спасать тебя и без давления."
        )
        priority = 0.5 + min(0.4, (self.valence_threshold - v) * 1.2)
        return Initiative(kind=self.id, hint=hint, priority=priority)


@dataclass
class GoalNudgeTrigger:
    """Заброшенная цель: о ней можно вспомнить вслух."""

    id: str = "goal_nudge"
    cooldown: float = 3600.0
    idle_min: float = 900.0
    min_age: float = 3600.0

    def check(self, ctx: TriggerContext) -> Initiative | None:
        goal = ctx.goals.most_stale(ctx.now, self.min_age)
        if goal is None:
            return None
        progress = f"сделано примерно на {int(goal.progress * 100)}%" if goal.progress > 0 else "пока почти не сдвинулось"
        hint = (
            f"Ты вспомнила про свою цель «{goal.title}» ({goal.description or 'без подробностей'}), "
            f"и она {progress}. Напиши первой: поделись сомнением, маленьким шагом или мыслью "
            "об этом — так, будто просто думала вслух, а не отчитываешься."
        )
        return Initiative(kind=self.id, hint=hint, priority=0.35 + goal.priority * 0.35, goal_id=goal.id)


DEFAULT_TRIGGERS: tuple[Trigger, ...] = (
    MissingYouTrigger(),
    LowMoodTrigger(),
    CuriosityTrigger(),
    GoalNudgeTrigger(),
)


class TriggerEngine:
    """Проверяет триггеры на каждом тике с учётом cooldown'ов и «темпа жизни»."""

    def __init__(
        self,
        triggers: tuple[Trigger, ...] | list[Trigger] | None = None,
        proactive_min_gap: float = 600.0,
        probability: float = 0.5,
        cooldown_scale: float = 1.0,
        rng: random.Random | None = None,
    ) -> None:
        self.triggers: list[Trigger] = list(triggers if triggers is not None else DEFAULT_TRIGGERS)
        self.proactive_min_gap = proactive_min_gap
        self.probability = probability
        self.cooldown_scale = cooldown_scale
        self.rng = rng or random.Random()
        self._last_fired: dict[str, float] = {}
        self.last_checked_ts: float | None = None

    def evaluate(self, ctx: TriggerContext) -> Initiative | None:
        if ctx.last_proactive_ts is not None and ctx.now - ctx.last_proactive_ts < self.proactive_min_gap:
            return None

        candidates: list[Initiative] = []
        for trigger in self.triggers:
            if ctx.idle_seconds < trigger.idle_min:
                continue
            last = self._last_fired.get(trigger.id)
            if last is not None and ctx.now - last < trigger.cooldown * self.cooldown_scale:
                continue
            initiative = trigger.check(ctx)
            if initiative is not None:
                candidates.append(initiative)

        if not candidates:
            return None
        candidates.sort(key=lambda i: i.priority, reverse=True)

        # Порог вероятности: чем выше приоритет, тем охотнее персонаж решается написать.
        for cand in candidates:
            chance = self.probability * (0.6 + cand.priority)
            if self.rng.random() <= min(1.0, chance):
                self._last_fired[cand.kind] = ctx.now
                return cand
        return None

    def serialize(self) -> dict:
        return {"last_fired": dict(self._last_fired)}

    def restore(self, data: dict) -> None:
        raw = data.get("last_fired", {}) if data else {}
        self._last_fired = {str(k): float(v) for k, v in raw.items()}
