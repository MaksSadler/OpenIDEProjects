from __future__ import annotations

from app.state import FeltState, Temperament, clamp


def make_state() -> FeltState:
    return FeltState.initial(Temperament(warmth=0.8, extraversion=0.5, neuroticism=0.5), now=0.0)


def test_initial_state_is_within_bounds():
    state = make_state()
    assert -1.0 <= state.mood.valence <= 1.0
    assert 0.0 <= state.mood.arousal <= 1.0
    assert 0.0 <= state.mood.energy <= 1.0
    assert set(state.emotions) == {
        "joy", "trust", "anticipation", "surprise", "fear", "sadness", "disgust", "anger"
    }
    assert all(0.0 <= v <= 1.0 for v in state.emotions.values())


def test_emotions_decay_over_time():
    state = make_state()
    state.apply(emotions={"joy": 0.9})
    peak = state.emotions["joy"]
    assert peak > 0.5

    state.decay(900, now=900)  # один период полураспада радости
    assert state.emotions["joy"] < peak * 0.65


def test_mood_returns_to_baseline():
    state = make_state()
    baseline = state.temperament.baseline_valence
    state.apply(valence=0.6)
    assert state.mood.valence > baseline

    state.decay(6 * 3600, now=6 * 3600)
    assert abs(state.mood.valence - baseline) < 0.1


def test_apply_saturates_and_clamps():
    state = make_state()
    for _ in range(20):
        state.apply(valence=0.5, arousal=0.5, emotions={"anger": 0.5})
    assert state.mood.valence <= 1.0
    assert state.mood.arousal <= 1.0
    assert state.emotions["anger"] <= 1.0


def test_needs_grow_with_time():
    state = make_state()
    before = state.needs.connection
    state.decay(1800, now=1800)  # полчаса одиночества
    assert state.needs.connection > before
    assert state.needs.rest >= 0.2


def test_describe_mentions_mood_and_needs():
    state = make_state()
    state.apply(valence=-0.3, emotions={"sadness": 0.5})
    state.needs.connection = 0.8
    text = state.describe()
    assert "Настроение" in text
    assert "грусть" in text.lower()
    assert "внимания" in text


def test_clamp_helper():
    assert clamp(5, 0, 1) == 1
    assert clamp(-5, 0, 1) == 0
    assert clamp(0.4, 0, 1) == 0.4
