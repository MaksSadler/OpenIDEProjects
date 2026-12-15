from __future__ import annotations

from app.affect import apply_stimuli, detect_stimuli
from app.state import FeltState, Temperament


def kinds(text: str) -> set[str]:
    return {s.kind for s in detect_stimuli(text)}


def test_detects_praise_and_affection():
    found = kinds("Спасибо, ты классная!")
    assert "gratitude" in found
    assert "affection" in found


def test_detects_insult():
    assert "insult" in kinds("Ты просто дура и бесишь")


def test_detects_rejection():
    assert "rejection" in kinds("Отстань, не пиши мне больше")


def test_detects_question_and_personal_share():
    found = kinds("Я думаю, что это сложно. А ты как?")
    assert "question" in found
    assert "personal_share" in found


def test_plain_love_is_warmth_not_affection():
    found = kinds("Я люблю кофе по утрам")
    assert "warmth" in found
    assert "affection" not in found


def test_neutral_text_gets_neutral_stimulus():
    assert kinds("Сегодня вторник") == {"neutral"}


def test_insult_lowers_valence_and_raises_anger():
    state = FeltState.initial(Temperament(), now=0)
    start = state.mood.valence
    delta = apply_stimuli(state, detect_stimuli("ты тупая"))
    assert delta < 0
    assert state.mood.valence < start
    assert state.emotions["anger"] > 0.1


def test_praise_lifts_mood():
    state = FeltState.initial(Temperament(), now=0)
    apply_stimuli(state, detect_stimuli("Ты молодец, спасибо!"))
    assert state.emotions["joy"] > 0.05
    assert state.mood.arousal > state.temperament.baseline_arousal


def test_repeated_insults_saturate():
    state = FeltState.initial(Temperament(), now=0)
    for _ in range(10):
        apply_stimuli(state, detect_stimuli("ненавижу тебя"))
    assert state.mood.valence >= -1.0
    assert state.emotions["anger"] <= 1.0
