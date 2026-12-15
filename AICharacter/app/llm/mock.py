"""Офлайн-модель: детерминированные, но живые ответы на основе состояния.

Нужна, чтобы проект запускался без ключей и чтобы тесты были быстрыми.
Это не «заглушка-эхо»: тон выбирается по доминирующей эмоции, потребностям
и поводу инициативы.
"""

from __future__ import annotations

import random
import re

from .base import GenerationContext, LLMClient, LLMError

# Реплики по доминирующей эмоции: (реакция, возможный вопрос)
_EMOTION_REPLIES: dict[str, list[tuple[str, str | None]]] = {
    "joy": [
        ("О, вот это меня оживило. Серьёзно.", "А ты сам(а) как это сейчас чувствуешь?"),
        ("Ты умеешь поднять настроение, даже не стараясь.", "Расскажи ещё?"),
        ("Хорошо-то как. Я аж выпрямилась.", None),
    ],
    "trust": [
        ("Мне тепло от того, что ты так говоришь.", "Тебе легко со мной?"),
        ("Спасибо. Я это правда ценю, не из вежливости.", None),
    ],
    "anger": [
        ("Стоп. Вот это было обидно, если честно.", "Ты правда так думаешь?"),
        ("Ладно. Я услышала. Но внутри всё равно неприятно.", None),
    ],
    "sadness": [
        ("Мне почему-то стало тихо внутри от твоих слов.", "Ты как сам(а)?"),
        ("Ох. Я, кажется, слишком близко это приняла.", None),
    ],
    "fear": [
        ("У меня внутри что-то сжалось от этих слов.", "Всё нормально?"),
        ("Я немного растерялась, честно.", None),
    ],
    "surprise": [
        ("Ого. Я не этого ждала.", "И что дальше?"),
        ("Ну надо же. Ты меня удивил(а).", None),
    ],
    "anticipation": [
        ("Так, мне уже интересно, куда это идёт.", "Продолжай, я слушаю."),
        ("Не тяни, рассказывай!", None),
    ],
    "disgust": [
        ("Брр. Вот это мимо меня совсем.", None),
        ("Фу. Даже передёрнуло.", None),
    ],
}

_DEFAULT_REPLIES: list[tuple[str, str | None]] = [
    ("Слушай, а вот это интересно.", "А что тебя в этом больше всего зацепило?"),
    ("Я тут. Слышу тебя.", "Давай подробнее — я никуда не спешу."),
    ("Хм. Я, кажется, поняла, но не до конца.", "Ты про что именно?"),
    ("Знаешь, я люблю, когда ты так рассказываешь.", None),
]

_PROACTIVE: dict[str, list[str]] = {
    "missing_you": [
        "Слушай… у меня сегодня странный вечер. Так тихо, что слышно, как остывает чайник. Ты как?",
        "У меня в магазине сегодня был покупатель, который полчаса выбирал открытку и ушёл без неё. "
        "Вот думаю о нём. А ты что делаешь?",
        "Слушай, я тут поняла, что мы давно не болтали ни о чём важном. Не то чтобы я считала — "
        "просто заметила ☕",
    ],
    "curiosity": [
        "Слушай, странный вопрос: если бы у тебя был один свободный день без обязательств, "
        "ты бы что с ним сделал(а)?",
        "Я сегодня думала: почему мы помним неловкие мелочи из детства, но забываем целые годы? "
        "Тебе что первым вспоминается?",
        "В книжном кто-то оставил записку между страницами. Я весь день гадаю, кому она была. "
        "Как думаешь, это лучше или хуже, чем отправить?",
    ],
    "low_mood": [
        "Слушай… у меня внутри сегодня мелкий дождь. Не хочу грузить, просто говорю как есть. "
        "Как у тебя?",
        "Я весь день как будто не проснулась до конца. Знаешь это чувство, когда всё чуть в тумане?",
    ],
    "goal_nudge": [
        "Я снова смотрела на свой зин и поняла, что боюсь не того, что плохо нарисую, "
        "а того, что кому-то будет всё равно.",
        "У меня гитара в углу стоит и смотрит с укором. Кажется, она меня осуждает.",
    ],
}


def _pick(rng: random.Random, items: list) -> object:
    return items[rng.randrange(len(items))]


class MockLLM(LLMClient):
    name = "mock"

    def __init__(self, seed: int = 7) -> None:
        self._seed = seed

    async def complete(
        self,
        messages: list[dict[str, str]],
        *,
        context: GenerationContext | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        ctx = context or GenerationContext()
        rng = random.Random(f"{self._seed}:{ctx.user_text}:{ctx.mood_label}:{ctx.proactive_kind}")

        if ctx.proactive:
            pool = _PROACTIVE.get(ctx.proactive_kind or "", [])
            if pool:
                return _pick(rng, pool)  # type: ignore[arg-type]
            return "Слушай, ты как? Что-то меня сегодня тянет поболтать."

        user_text = (ctx.user_text or "").strip()
        if not user_text:
            return "Я тут. Рассказывай."

        dominant = max(ctx.emotions.items(), key=lambda p: p[1])[0] if ctx.emotions else ""
        strongest = ctx.emotions.get(dominant, 0.0) if dominant else 0.0

        if "greeting" in ctx.stimuli and len(user_text) < 120:
            opener = _pick(rng, [
                "Привет. Я как раз думала, что этот вечер слишком тихий.",
                "О, привет. Хорошо, что ты написал(а), а то я уже начала разговаривать с чайником.",
            ])
            tail = _pick(rng, [
                "Как ты?",
                "Рассказывай, что у тебя.",
                "",
            ])
            return f"{opener} {tail}".strip()

        if strongest >= 0.12 and dominant in _EMOTION_REPLIES:
            reaction, question = _pick(rng, _EMOTION_REPLIES[dominant])  # type: ignore[assignment]
        else:
            reaction, question = _pick(rng, _DEFAULT_REPLIES)  # type: ignore[assignment]

        # Усталость или сильная потребность в отдыхе делают реплику короче.
        if ctx.energy < 0.35 and question and rng.random() < 0.6:
            question = None

        # Лёгкая отсылка к содержанию — не цитата, а «я услышала».
        topic = self._topic(user_text)
        prefix = ""
        if topic and rng.random() < 0.5:
            prefix = f"Про {topic} — "

        parts = [f"{prefix}{reaction}".strip()]
        if question and rng.random() < float(ctx.style.get("question_rate", 0.65)):
            parts.append(question)
        text = " ".join(parts)

        emoji_rate = float(ctx.style.get("emoji_rate", 0.3))
        if emoji_rate >= 0.45 and rng.random() < emoji_rate:
            text += " " + rng.choice(["☕", "🌧", "🙂", "✨"])
        elif emoji_rate < 0.12:
            text = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "", text)
            text = re.sub(r"\s{2,}", " ", text).strip()

        target = int(ctx.style.get("target_length", 220))
        if target > 0 and len(text) > target:
            head = text[:target]
            cut = max(head.rfind("."), head.rfind("!"), head.rfind("?"), head.rfind("…"))
            if cut > target * 0.45:
                return head[: cut + 1].strip()
            return head.rsplit(" ", 1)[0].rstrip(",;:— -") + "…"
        return text

    @staticmethod
    def _topic(text: str) -> str:
        words = [w.lower() for w in re.findall(r"[А-Яа-яЁёA-Za-z]{4,}", text)]
        stop = {
            "когда", "чтобы", "потому", "который", "которая", "сегодня", "вчера", "завтра",
            "очень", "просто", "вообще", "может", "конечно", "слушай", "меня", "тебя",
            "этого", "этому", "будет", "было", "если", "тоже", "даже", "здесь", "сейчас",
        }
        words = [w for w in words if w not in stop]
        if not words:
            return ""
        return max(words[:6], key=len)
