from __future__ import annotations

import json
from pathlib import Path

from pydantic import BaseModel, Field, field_validator

from .goals import GoalSeed
from .state import Temperament


class CharacterCard(BaseModel):
    id: str
    name: str
    age: int | None = None
    pronouns: str = "она/её"
    occupation: str = ""
    backstory: str = ""
    traits: list[str] = Field(default_factory=list)
    values: list[str] = Field(default_factory=list)
    fears: list[str] = Field(default_factory=list)
    quirks: list[str] = Field(default_factory=list)
    speech_style: str = ""
    boundaries: list[str] = Field(default_factory=list)
    greeting: str = "Привет."
    temperament: Temperament = Field(default_factory=Temperament)
    goals: list[GoalSeed] = Field(default_factory=list)
    language: str = "ru"

    @field_validator("id", "name")
    @classmethod
    def _non_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("поле не может быть пустым")
        return v


def load_character(path: Path) -> CharacterCard:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return CharacterCard.model_validate(raw)
