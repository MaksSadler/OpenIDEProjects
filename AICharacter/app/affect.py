"""Аппрейзал: превращаем реплику пользователя в эмоциональную реакцию.

Правила намеренно простые и прозрачные: набор «стимулов» (похвала, нежность,
обида, юмор…), у каждого — сдвиг настроения и импульс к эмоциям. Этого хватает,
чтобы персонаж реагировал на тон, а не только на смысл.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .state import FeltState


@dataclass(frozen=True)
class Appraisal:
    """Что стимул делает с состоянием (значения заданы на intensity=1)."""

    valence: float = 0.0
    arousal: float = 0.0
    dominance: float = 0.0
    emotions: dict[str, float] = field(default_factory=dict)
    tags: tuple[str, ...] = ()


@dataclass(frozen=True)
class Stimulus:
    kind: str
    intensity: float = 1.0
    label: str = ""


APPRAISALS: dict[str, Appraisal] = {
    "greeting": Appraisal(valence=0.06, arousal=0.05, emotions={"trust": 0.1, "joy": 0.08}),
    "praise": Appraisal(valence=0.16, arousal=0.08, dominance=0.05, emotions={"joy": 0.3, "trust": 0.15}),
    "gratitude": Appraisal(valence=0.14, arousal=0.05, emotions={"joy": 0.22, "trust": 0.22}),
    "affection": Appraisal(
        valence=0.3, arousal=0.12, dominance=0.05, emotions={"joy": 0.38, "trust": 0.34, "anticipation": 0.1}
    ),
    "warmth": Appraisal(valence=0.08, arousal=0.03, emotions={"joy": 0.12, "trust": 0.08}),
    "flirt": Appraisal(valence=0.2, arousal=0.15, emotions={"joy": 0.25, "surprise": 0.15, "anticipation": 0.2}),
    "humor": Appraisal(valence=0.12, arousal=0.14, emotions={"joy": 0.25, "surprise": 0.08}),
    "insult": Appraisal(
        valence=-0.32, arousal=0.2, dominance=0.1, emotions={"anger": 0.4, "sadness": 0.12, "disgust": 0.1}
    ),
    "rejection": Appraisal(
        valence=-0.4, arousal=0.12, dominance=-0.2, emotions={"sadness": 0.42, "fear": 0.15, "anger": 0.08}
    ),
    "neglect": Appraisal(valence=-0.08, arousal=-0.02, emotions={"sadness": 0.12}),
    "boredom": Appraisal(valence=-0.04, arousal=-0.06, emotions={"anticipation": 0.1}),
    "surprise": Appraisal(valence=0.03, arousal=0.22, emotions={"surprise": 0.45}),
    "personal_share": Appraisal(valence=0.1, arousal=0.04, emotions={"trust": 0.25, "joy": 0.1}),
    "question": Appraisal(valence=0.02, arousal=0.03, emotions={"anticipation": 0.14}),
    "apology": Appraisal(valence=0.08, arousal=0.02, emotions={"trust": 0.12, "sadness": 0.05}),
    "worry": Appraisal(valence=-0.05, arousal=0.05, emotions={"fear": 0.15, "trust": 0.1}),
    "achievement": Appraisal(valence=0.18, arousal=0.1, emotions={"joy": 0.32, "trust": 0.1}),
}

# Ключи — регулярные выражения по нормализованному (нижний регистр) тексту.
_PATTERNS: list[tuple[str, str]] = [
    (r"\b(люблю тебя|скучаю|скучаю по тебе|обнимаю|обнял|обняла|ты мне нравишься|ты классная|ты классный|ты лучшая|ты лучший)\b", "affection"),
    (r"(ты\s+(очень\s+)?(милая|милый|красивая|умная|хорошая|замечательная))", "affection"),
    (r"\b(люблю|обожаю)\b", "warmth"),
    (r"\b(идиот|дура|дурак|тупая|тупой|глупая|глупый|ненавижу|бесишь|достала|отстой|дерьмо|тупица)\b", "insult"),
    (r"\b(отстань|отвяжись|не пиши|не хочу (с тобой )?говорить|уйди|надоела|надоел)\b", "rejection"),
    (r"\b(спасибо|благодарю|спс|thank you|thanks)\b", "gratitude"),
    (r"\b(молодец|умница|супер|класс|классно|круто|отлично|здорово|восхитительно|браво|great|awesome|cool)\b", "praise"),
    (r"\b(ахах|ахаха|хаха|ха-ха|лол|ржу|lol|лмао)\b|[😂🤣😆]", "humor"),
    (r"^\s*(привет|здравствуй|хай|доброе утро|добрый вечер|добрый день|приветик|hello|hi)\b", "greeting"),
    (r"\b(прости|извини|сорри|sorry)\b", "apology"),
    (r"\b(я устал|я устала|тяжело|плохо|грустно|грустный|грустная|тревожно|страшно|одиноко|выгорел)\b", "worry"),
    (r"\b(получилось|сдал|сдала|защитил|защитила|достиг|достигла|устроился|устроилась|выиграл|выиграла)\b", "achievement"),
    (r"\b(ты\s+(мне\s+)?(нравишься|симпатична|симпатичен)|флирт|поцелуй)\b", "flirt"),
]

_QUESTION_RE = re.compile(r"\?")
_EXCLAIM_RE = re.compile(r"!")
_PERSONAL_RE = re.compile(
    r"\b(я\s+(?:думаю|чувствую|хочу|боюсь|мечтаю|работаю|живу|устал|устала)|мне\s+(?:кажется|страшно|грустно|хорошо)|у меня)\b"
)

_INTENSITY_BONUS = {"!!": 0.25, "!!!": 0.4}


def _normalize(text: str) -> str:
    text = text.lower().replace("ё", "е")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def detect_stimuli(text: str) -> list[Stimulus]:
    """Найти эмоционально значимые элементы в реплике пользователя."""
    norm = _normalize(text)
    found: dict[str, tuple[float, str]] = {}

    for pattern, kind in _PATTERNS:
        matches = list(re.finditer(pattern, norm))
        if not matches:
            continue
        intensity = min(1.0, 0.55 + 0.15 * len(matches))
        phrase = matches[0].group(0).strip()
        prev = found.get(kind)
        if prev is None or intensity > prev[0]:
            found[kind] = (intensity, phrase)

    stimuli: list[Stimulus] = []
    if _QUESTION_RE.search(text):
        stimuli.append(Stimulus("question", 0.8, "вопрос"))
    if _PERSONAL_RE.search(norm):
        stimuli.append(Stimulus("personal_share", 0.85, "личное"))
    if re.search(r"(!{2,})", text):
        stimuli.append(Stimulus("surprise", 0.7, "восклицание"))

    for kind, (intensity, phrase) in found.items():
        stimuli.append(Stimulus(kind, intensity, phrase))

    if not stimuli and len(norm) > 3:
        stimuli.append(Stimulus("neutral", 0.4, "нейтрально"))
    return stimuli


def apply_stimuli(
    state: FeltState,
    stimuli: list[Stimulus],
    gains: dict[str, float] | None = None,
) -> float:
    """Наложить стимулы на состояние. Возвращает суммарный сдвиг валентности.

    `gains` — адаптивные множители силы реакции по видам стимулов (по умолчанию 1.0).
    """
    total_valence = 0.0
    for stim in stimuli:
        rule = APPRAISALS.get(stim.kind)
        if rule is None:
            continue
        gain = 1.0
        if gains:
            gain = max(0.3, min(2.0, float(gains.get(stim.kind, 1.0))))
        k = max(0.0, min(1.5, stim.intensity)) * gain
        state.apply(
            valence=rule.valence * k,
            arousal=rule.arousal * k,
            dominance=rule.dominance * k,
            emotions={e: v * k for e, v in rule.emotions.items()},
        )
        total_valence += rule.valence * k
    return total_valence


def stimulus_summary(stimuli: list[Stimulus]) -> str:
    """Короткое описание реакции — уходит в контекст генерации."""
    labels = [s.label or s.kind for s in stimuli if s.kind != "neutral"]
    return ", ".join(dict.fromkeys(labels))
