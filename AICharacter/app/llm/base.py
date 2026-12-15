from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class LLMError(RuntimeError):
    """Любая проблема генерации: сеть, ключ, пустой ответ."""


@dataclass
class GenerationContext:
    """Структурированное состояние — чтобы mock и логи могли его использовать."""

    character_name: str = ""
    mood_label: str = ""
    valence: float = 0.0
    arousal: float = 0.5
    energy: float = 0.6
    emotions: dict[str, float] = field(default_factory=dict)
    needs: dict[str, float] = field(default_factory=dict)
    user_text: str = ""
    stimuli: list[str] = field(default_factory=list)
    proactive: bool = False
    proactive_kind: str | None = None
    language: str = "ru"
    # Адаптивный стиль: target_length, emoji_rate, question_rate
    style: dict = field(default_factory=dict)


class LLMClient(Protocol):
    name: str

    async def complete(
        self,
        messages: list[dict[str, str]],
        *,
        context: GenerationContext | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str: ...
