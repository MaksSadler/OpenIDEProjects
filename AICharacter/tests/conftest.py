from __future__ import annotations

import random

import pytest

from app.character import CharacterCard
from app.goals import GoalSeed
from app.llm import MockLLM
from app.memory import InMemoryStore
from app.runtime import CharacterRuntime
from app.state import Temperament


class FakeClock:
    def __init__(self, start: float = 1_700_000_000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> float:
        self.now += seconds
        return self.now


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def card() -> CharacterCard:
    return CharacterCard(
        id="test",
        name="Лина",
        age=27,
        occupation="продавщица в книжном",
        backstory="Рисует зины и боится, что жизнь останется черновиком.",
        traits=["ироничная", "наблюдательная"],
        values=["честность без жестокости"],
        fears=["остаться одной"],
        quirks=["называет настроение погодой"],
        speech_style="короткие живые фразы",
        greeting="Привет.",
        temperament=Temperament(
            openness=0.75,
            extraversion=0.5,
            agreeableness=0.65,
            neuroticism=0.5,
            playfulness=0.7,
            warmth=0.75,
            curiosity=0.7,
        ),
        goals=[GoalSeed(title="Дорисовать зин", description="осталось шесть разворотов", priority=0.8)],
    )


@pytest.fixture
def runtime(card, clock) -> CharacterRuntime:
    return CharacterRuntime(
        card,
        MockLLM(seed=1),
        InMemoryStore(),
        clock=clock,
        rng=random.Random(42),
        proactive_min_gap=0.0,
        proactive_probability=1.0,
        save_every=0.0,
    )
