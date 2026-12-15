from __future__ import annotations

import random

from app.goals import (
    CuriosityTrigger,
    Goal,
    GoalBoard,
    Initiative,
    MissingYouTrigger,
    TriggerContext,
    TriggerEngine,
)
from app.state import FeltState, Temperament


def ctx_with(state: FeltState, now: float, idle: float, goals: GoalBoard | None = None,
             last_proactive: float | None = None) -> TriggerContext:
    return TriggerContext(
        state=state,
        goals=goals or GoalBoard(),
        now=now,
        idle_seconds=idle,
        last_proactive_ts=last_proactive,
    )


def test_goal_board_tracks_progress_and_completion():
    board = GoalBoard([Goal(title="Зин", priority=0.8, created_at=0)])
    goal_id = board.goals[0].id
    board.advance(goal_id, 0.5, now=10)
    assert board.goals[0].progress == 0.5
    assert board.goals[0].last_advanced_at == 10

    board.advance(goal_id, 0.7, now=20)
    assert board.goals[0].progress == 1.0
    assert board.goals[0].status == "done"
    assert board.active() == []


def test_most_stale_returns_longest_idle_goal():
    board = GoalBoard(
        [
            Goal(title="Старая", priority=0.5, created_at=0, last_advanced_at=0),
            Goal(title="Свежая", priority=0.9, created_at=0, last_advanced_at=9000),
        ]
    )
    stale = board.most_stale(now=10_000, min_age=3600)
    assert stale is not None
    assert stale.title == "Старая"


def test_missing_you_fires_when_lonely_and_idle():
    state = FeltState.initial(Temperament(), now=0)
    state.needs.connection = 0.9
    engine = TriggerEngine(
        triggers=[MissingYouTrigger()], proactive_min_gap=0, probability=1.0, rng=random.Random(1)
    )
    initiative = engine.evaluate(ctx_with(state, now=10_000, idle=1000))
    assert isinstance(initiative, Initiative)
    assert initiative.kind == "missing_you"


def test_missing_you_does_not_fire_when_recently_active():
    state = FeltState.initial(Temperament(), now=0)
    state.needs.connection = 0.9
    engine = TriggerEngine(
        triggers=[MissingYouTrigger()], proactive_min_gap=0, probability=1.0, rng=random.Random(1)
    )
    assert engine.evaluate(ctx_with(state, now=10_000, idle=10)) is None


def test_global_min_gap_blocks_second_message():
    state = FeltState.initial(Temperament(), now=0)
    state.needs.connection = 0.9
    engine = TriggerEngine(
        triggers=[MissingYouTrigger()], proactive_min_gap=600, probability=1.0, rng=random.Random(1)
    )
    first = engine.evaluate(ctx_with(state, now=10_000, idle=1000))
    assert first is not None
    blocked = engine.evaluate(ctx_with(state, now=10_100, idle=1100, last_proactive=10_000))
    assert blocked is None


def test_trigger_cooldown_prevents_spam():
    state = FeltState.initial(Temperament(), now=0)
    state.needs.connection = 0.9
    trigger = MissingYouTrigger(cooldown=3600)
    engine = TriggerEngine(triggers=[trigger], proactive_min_gap=0, probability=1.0, rng=random.Random(1))
    assert engine.evaluate(ctx_with(state, now=10_000, idle=1000)) is not None
    assert engine.evaluate(ctx_with(state, now=10_500, idle=1500)) is None
    assert engine.evaluate(ctx_with(state, now=14_000, idle=5000)) is not None


def test_curiosity_trigger_uses_stimulation_need():
    state = FeltState.initial(Temperament(), now=0)
    state.needs.stimulation = 0.95
    engine = TriggerEngine(
        triggers=[CuriosityTrigger()], proactive_min_gap=0, probability=1.0, rng=random.Random(1)
    )
    initiative = engine.evaluate(ctx_with(state, now=10_000, idle=2000))
    assert initiative is not None
    assert initiative.kind == "curiosity"
