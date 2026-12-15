"""FeltState — «ощущаемое» состояние персонажа.

Состоит из:
* темперамента — устойчивого характера (почти не меняется);
* настроения — PAD-оси (valence / arousal / dominance) + энергия;
* эмоций — кратковременных аффектов (модель Плутчика), которые затухают;
* потребностей — связь / стимуляция / отдых, которые накапливаются со временем.

Всё живое в этом модуле: `decay` двигает состояние к базовой линии,
`apply` накладывает мгновенную реакцию (аппрейзал).
"""

from __future__ import annotations

from typing import Dict

from pydantic import BaseModel, Field, field_validator

EMOTIONS: tuple[str, ...] = (
    "joy",
    "trust",
    "anticipation",
    "surprise",
    "fear",
    "sadness",
    "disgust",
    "anger",
)

# Период полураспада эмоции в секундах (сколько живёт чувство без подкрепления).
EMOTION_HALF_LIFE: dict[str, float] = {
    "joy": 900.0,
    "trust": 3600.0,
    "anticipation": 1200.0,
    "surprise": 90.0,
    "fear": 600.0,
    "sadness": 2400.0,
    "disgust": 1800.0,
    "anger": 900.0,
}

MOOD_HALF_LIFE: dict[str, float] = {
    "valence": 1800.0,
    "arousal": 900.0,
    "dominance": 2400.0,
    "energy": 5400.0,
}

EMOTION_RU: dict[str, str] = {
    "joy": "радость",
    "trust": "доверие",
    "anticipation": "предвкушение",
    "surprise": "удивление",
    "fear": "тревога",
    "sadness": "грусть",
    "disgust": "отвращение",
    "anger": "злость",
}

NEED_RU: dict[str, str] = {
    "connection": "общение",
    "stimulation": "стимуляция",
    "rest": "отдых",
}


def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def _half_life_factor(dt: float, half_life: float) -> float:
    """Насколько доля «отклонения от базы» остаётся спустя dt секунд."""
    if dt <= 0:
        return 1.0
    return 0.5 ** (dt / half_life)


class Temperament(BaseModel):
    """Устойчивые черты. 0..1, где 0.5 — середина шкалы."""

    openness: float = 0.6
    conscientiousness: float = 0.5
    extraversion: float = 0.5
    agreeableness: float = 0.6
    neuroticism: float = 0.4
    playfulness: float = 0.6
    warmth: float = 0.65
    curiosity: float = 0.65
    volatility: float = 0.35

    @field_validator("*")
    @classmethod
    def _clamp_unit(cls, v: float) -> float:
        return clamp(v, 0.0, 1.0)

    @property
    def baseline_valence(self) -> float:
        raw = 0.28 * self.warmth + 0.22 * self.extraversion + 0.18 * self.playfulness - 0.55 * self.neuroticism
        return clamp(raw, -1.0, 1.0)

    @property
    def baseline_arousal(self) -> float:
        raw = 0.3 + 0.38 * self.extraversion + 0.2 * self.playfulness - 0.18 * self.neuroticism
        return clamp(raw, 0.0, 1.0)

    @property
    def baseline_dominance(self) -> float:
        raw = 0.2 + 0.35 * self.extraversion + 0.25 * self.agreeableness - 0.2 * self.neuroticism
        return clamp(raw, 0.0, 1.0)

    @property
    def baseline_energy(self) -> float:
        raw = 0.58 + 0.18 * self.extraversion + 0.1 * self.conscientiousness - 0.22 * self.neuroticism
        return clamp(raw, 0.0, 1.0)


class Mood(BaseModel):
    valence: float = 0.0
    arousal: float = 0.45
    dominance: float = 0.45
    energy: float = 0.65

    @field_validator("valence")
    @classmethod
    def _clamp_valence(cls, v: float) -> float:
        return clamp(v, -1.0, 1.0)

    @field_validator("arousal", "dominance", "energy")
    @classmethod
    def _clamp_unit(cls, v: float) -> float:
        return clamp(v, 0.0, 1.0)


class Needs(BaseModel):
    """0 — потребность удовлетворена, 1 — критически «чешется»."""

    connection: float = 0.35
    stimulation: float = 0.35
    rest: float = 0.2

    @field_validator("*")
    @classmethod
    def _clamp_unit(cls, v: float) -> float:
        return clamp(v, 0.0, 1.0)


class FeltState(BaseModel):
    temperament: Temperament = Field(default_factory=Temperament)
    mood: Mood = Field(default_factory=Mood)
    emotions: Dict[str, float] = Field(default_factory=lambda: {e: 0.0 for e in EMOTIONS})
    needs: Needs = Field(default_factory=Needs)
    updated_at: float = 0.0

    # ------------------------------------------------------------------ init
    @classmethod
    def initial(cls, temperament: Temperament, now: float = 0.0) -> "FeltState":
        return cls(
            temperament=temperament,
            mood=Mood(
                valence=temperament.baseline_valence,
                arousal=temperament.baseline_arousal,
                dominance=temperament.baseline_dominance,
                energy=temperament.baseline_energy,
            ),
            emotions={e: 0.0 for e in EMOTIONS},
            needs=Needs(),
            updated_at=now,
        )

    # --------------------------------------------------------------- dynamics
    def decay(self, dt: float, now: float | None = None) -> None:
        """Приблизить состояние к базовой линии и «прожить» dt секунд."""
        if dt < 0:
            dt = 0.0
        t = self.temperament

        # Настроение — экспоненциальное возвращение к базе.
        for name, half_life in MOOD_HALF_LIFE.items():
            base = getattr(t, f"baseline_{name}")
            cur = getattr(self.mood, name)
            remain = _half_life_factor(dt, half_life)
            setattr(self.mood, name, base + (cur - base) * remain)

        # Эмоции — просто затухают.
        for emo in list(self.emotions.keys()):
            hl = EMOTION_HALF_LIFE.get(emo, 1200.0)
            self.emotions[emo] = clamp(self.emotions[emo] * _half_life_factor(dt, hl), 0.0, 1.0)

        # Потребности растут. Скорость зависит от темперамента.
        minutes = dt / 60.0
        if minutes > 0:
            conn_rate = 0.012 * (0.5 + t.extraversion) * max(0.4, 1.25 - 0.25 * self.mood.valence)
            stim_rate = 0.013 * (0.4 + t.curiosity) * max(0.4, 1.2 - 0.3 * self.mood.arousal)
            rest_rate = 0.010 * (0.6 + t.neuroticism) * max(0.4, 1.3 - 0.5 * self.mood.energy)
            self.needs.connection = clamp(self.needs.connection + conn_rate * minutes, 0.0, 1.0)
            self.needs.stimulation = clamp(self.needs.stimulation + stim_rate * minutes, 0.0, 1.0)
            self.needs.rest = clamp(self.needs.rest + rest_rate * minutes, 0.0, 1.0)

        # Низкая энергия тянет настроение вниз; высокая — слегка поднимает.
        if self.mood.energy < 0.3:
            self.mood.valence = clamp(self.mood.valence - 0.004 * minutes * (0.3 - self.mood.energy) / 0.3, -1.0, 1.0)

        self.updated_at = now if now is not None else self.updated_at + dt

    def apply(
        self,
        *,
        valence: float = 0.0,
        arousal: float = 0.0,
        dominance: float = 0.0,
        energy: float = 0.0,
        emotions: Dict[str, float] | None = None,
    ) -> None:
        """Мгновенная реакция на стимул. Эмоции складываются с насыщением."""
        # Насыщение: чем ближе к 1, тем меньше эффект (нельзя разозлиться бесконечно).
        self.mood.valence = clamp(self.mood.valence + valence, -1.0, 1.0)
        self.mood.arousal = clamp(self.mood.arousal + arousal, 0.0, 1.0)
        self.mood.dominance = clamp(self.mood.dominance + dominance, 0.0, 1.0)
        self.mood.energy = clamp(self.mood.energy + energy, 0.0, 1.0)
        if emotions:
            for emo, delta in emotions.items():
                prev = self.emotions.get(emo, 0.0)
                room = 1.0 - prev
                self.emotions[emo] = clamp(prev + delta * (0.35 + 0.65 * room), 0.0, 1.0)

    # -------------------------------------------------------------- rendering
    def dominant_emotions(self, threshold: float = 0.08, limit: int = 3) -> list[tuple[str, float]]:
        items = [(e, v) for e, v in self.emotions.items() if v >= threshold]
        items.sort(key=lambda p: p[1], reverse=True)
        return items[:limit]

    def mood_label(self) -> str:
        v, a = self.mood.valence, self.mood.arousal
        if v >= 0.35:
            return "воодушевление" if a >= 0.55 else "тёплый покой"
        if v >= 0.1:
            return "оживление" if a >= 0.55 else "мягкая доброжелательность"
        if v > -0.12:
            return "напряжённое равновесие" if a >= 0.55 else "тихая нейтральность"
        if v > -0.4:
            return "тревожное смятение" if a >= 0.55 else "лёгкая хандра"
        return "на грани срыва" if a >= 0.55 else "тяжёлая грусть"

    def describe(self) -> str:
        """Текстовое описание состояния для системного промпта (без цифр)."""
        parts: list[str] = [f"Настроение: {self.mood_label()}."]
        dom = self.dominant_emotions()
        if dom:
            emo_str = ", ".join(f"{EMOTION_RU.get(e, e)} ({v:.1f})" for e, v in dom)
            parts.append(f"Сильнее всего сейчас: {emo_str}.")
        energy_note = "бодрость" if self.mood.energy >= 0.6 else ("усталость" if self.mood.energy < 0.35 else "средний тонус")
        parts.append(f"Энергия: {energy_note}; возбуждение {self.mood.arousal:.1f} из 1.")

        need_notes: list[str] = []
        if self.needs.connection >= 0.55:
            need_notes.append("хочется внимания и живого контакта")
        if self.needs.stimulation >= 0.6:
            need_notes.append("скучно, хочется новой мысли или темы")
        if self.needs.rest >= 0.65:
            need_notes.append("накопилась усталость")
        if self.needs.connection <= 0.25:
            need_notes.append("контакта пока достаточно")
        if need_notes:
            parts.append("Потребности: " + "; ".join(need_notes) + ".")
        return " ".join(parts)

    # ------------------------------------------------------------ persistence
    def snapshot(self) -> dict:
        return {
            "mood_label": self.mood_label(),
            "valence": round(self.mood.valence, 3),
            "arousal": round(self.mood.arousal, 3),
            "dominance": round(self.mood.dominance, 3),
            "energy": round(self.mood.energy, 3),
            "emotions": {k: round(v, 3) for k, v in self.emotions.items() if v > 0.01},
            "needs": {k: round(v, 3) for k, v in self.needs.model_dump().items()},
        }


def emotion_to_ru(name: str) -> str:
    return EMOTION_RU.get(name, name)
