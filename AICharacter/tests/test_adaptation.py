from __future__ import annotations

import asyncio
import random

import pytest

from app.adaptation import (
    LIMITS,
    AdaptationBlocked,
    AdaptationEngine,
    detect_feedback,
)
from app.goals import MissingYouTrigger, TriggerEngine
from app.llm import MockLLM
from app.memory import Episode, InMemoryStore
from app.persistence import JsonStateStore
from app.runtime import CharacterRuntime, apply_style_rules


def run(coro):
    return asyncio.run(coro)


# ------------------------------------------------------------- detection rules
def test_detects_length_and_emoji_requests():
    assert "length_down" in detect_feedback("Говори короче, пожалуйста")
    assert "length_up" in detect_feedback("Расскажи подробнее, мне интересно")
    assert "emoji_down" in detect_feedback("Давай без эмодзи")
    assert "questions_down" in detect_feedback("Задавай меньше вопросов")
    assert "memory_boost" in detect_feedback("Ты забываешь, что я говорил")


def test_negated_proactive_request_does_not_enable_it():
    signals = detect_feedback("Не пиши мне первой, пожалуйста")
    assert "proactive_off" in signals
    assert "proactive_on" not in signals


def test_plain_proactive_request_enables_it():
    assert "proactive_on" in detect_feedback("Можешь писать первой, если захочешь")
    assert "proactive_on" in detect_feedback("Пиши первой, не бойся")


def test_neutral_message_has_no_feedback_signals():
    assert detect_feedback("Ты молодец, спасибо!") == []
    assert detect_feedback("Как прошёл день?") == []


# --------------------------------------------------------------- explicit data
def test_explicit_length_down_changes_param_and_logs_evidence():
    async def go():
        engine = AdaptationEngine()
        events = await engine.observe_user_text("Слушай, говори короче, слишком длинно", now=10)
        assert engine.params.style.target_length < 220
        assert engine.params.style.length_pinned is True
        ev = next(e for e in events if e.signal == "length_down")
        assert ev.target == "длина ответа"
        assert ev.before == 220
        assert ev.after == engine.params.style.target_length
        assert "короче" in ev.evidence

    run(go())


def test_bounds_are_enforced_after_many_requests():
    async def go():
        engine = AdaptationEngine()
        for i in range(20):
            await engine.observe_user_text("говори короче", now=i)
        assert engine.params.style.target_length == LIMITS["target_length"][0]
        for i in range(30):
            await engine.observe_user_text("говори подробнее", now=100 + i)
        assert engine.params.style.target_length == LIMITS["target_length"][1]
        for i in range(10):
            await engine.observe_user_text("пиши чаще", now=200 + i)
        assert engine.params.triggers.probability <= LIMITS["trigger_probability"][1]
        assert engine.params.triggers.cooldown_scale >= LIMITS["cooldown_scale"][0]

    run(go())


def test_memory_feedback_rewrites_normalized_weights():
    async def go():
        engine = AdaptationEngine()
        before = engine.memory_weights()
        events = await engine.observe_user_text("Ты забываешь, что я рассказывал", now=5)
        after = engine.memory_weights()
        assert after["relevance"] > before["relevance"]
        assert abs(sum(after.values()) - 1.0) < 0.01
        assert all(LIMITS["weight"][0] <= v <= LIMITS["weight"][1] for v in after.values())
        assert any(e.signal == "memory_boost" and e.target == "веса поиска памяти" for e in events)

    run(go())


def test_emoji_down_pins_zero_and_blocks_implicit_growth():
    async def go():
        engine = AdaptationEngine()
        await engine.observe_user_text("без эмодзи, пожалуйста", now=1)
        assert engine.params.style.emoji_rate == 0.0
        assert engine.params.style.emoji_pinned is True
        for i in range(10):
            await engine.observe_turn("привет 😂😂 как дела 😂", "ок", now=10 + i)
        assert engine.params.style.emoji_rate == 0.0

    run(go())


# --------------------------------------------------------------- implicit data
def test_implicit_length_adapts_to_user_messages():
    async def go():
        engine = AdaptationEngine()
        start = engine.params.style.target_length
        long_text = "Я сегодня очень долго рассказывал про свой день и всякие мелочи. " * 5
        events = []
        for i in range(12):
            events.extend(await engine.observe_turn(long_text, "ответ", now=i))
        assert engine.params.style.target_length > start
        assert any(e.signal == "implicit_length" for e in events)
        assert engine.params.style.target_length <= LIMITS["target_length"][1]

    run(go())


def test_implicit_emoji_grows_when_user_uses_emoji():
    async def go():
        engine = AdaptationEngine()
        start = engine.params.style.emoji_rate
        events = []
        for i in range(4):
            events.extend(await engine.observe_turn("как же классно ☕", "ок", now=i))
        assert engine.params.style.emoji_rate > start
        assert any(e.signal == "implicit_emoji" for e in events)

    run(go())


def test_expressiveness_calibrates_appraisal_gains():
    async def go():
        engine = AdaptationEngine()
        before = engine.effective_gains()["praise"]
        events = []
        loud = "СПАСИБО ОГРОМНОЕ!!! ЭТО ПРОСТО ВОСТОРГ!!!! 😂😂😂"
        for i in range(6):
            events.extend(await engine.observe_user_text(loud, now=i))
        assert engine.params.expressiveness > 0.5
        assert engine.params.expr_bucket == "high"
        after = engine.effective_gains()["praise"]
        assert after < before
        assert after >= LIMITS["appraisal_gain"][0]
        assert any(e.signal == "expressiveness" for e in events)

    run(go())


def test_interests_are_detected_and_enter_prompt():
    async def go():
        engine = AdaptationEngine()
        events = []
        for i in range(4):
            events.extend(await engine.observe_user_text("гитара", now=i))
        assert "гитара" in engine.top_interests()
        assert any(e.signal == "interest" and "гитара" in e.target for e in events)

    run(go())


# ------------------------------------------------------------------ persistence
def test_adaptation_persists_and_resets(tmp_path):
    async def go():
        store = JsonStateStore(tmp_path / "adaptation.json")
        engine = AdaptationEngine(store)
        await engine.observe_user_text("говори короче", now=10)
        await engine.observe_user_text("без эмодзи", now=11)
        await engine.save(force=True)
        assert (tmp_path / "adaptation.json").is_file()

        restored = AdaptationEngine(JsonStateStore(tmp_path / "adaptation.json"))
        await restored.load(now=12)
        assert restored.params.style.target_length == engine.params.style.target_length
        assert restored.params.style.emoji_rate == 0.0
        assert len(restored.events) == len(engine.events)

        await restored.reset(now=13)
        assert restored.params.style.target_length == 220
        assert restored.params.style.emoji_rate == 0.3
        assert restored.params.style.length_pinned is False
        assert restored.events == []

        after_reset = AdaptationEngine(JsonStateStore(tmp_path / "adaptation.json"))
        await after_reset.load(now=14)
        assert after_reset.params.style.target_length == 220
        assert after_reset.events == []

    run(go())


# ----------------------------------------------------------- memory weights use
def test_memory_weights_change_search_ranking():
    async def go():
        store = InMemoryStore()
        await store.add_episode(Episode(role="user", text="кофе с корицей", ts=0, salience=0.2))
        await store.add_episode(Episode(role="user", text="совсем другое", ts=10_000, salience=0.9))

        default_rank = await store.search("кофе", limit=2, now=10_000)
        assert default_rank[0].text == "кофе с корицей"

        recency_heavy = {"relevance": 0.05, "recency": 0.5, "salience": 0.4, "congruence": 0.05}
        skewed = await store.search("кофе", limit=2, now=10_000, weights=recency_heavy)
        assert skewed[0].text == "совсем другое"

    run(go())


# -------------------------------------------------------------- runtime wiring
def make_rt(card, clock):
    rt = CharacterRuntime(
        card,
        MockLLM(seed=1),
        InMemoryStore(),
        clock=clock,
        rng=random.Random(1),
        trigger_engine=TriggerEngine(
            triggers=[MissingYouTrigger()], proactive_min_gap=0.0, probability=1.0, rng=random.Random(1)
        ),
        save_every=0.0,
    )
    return rt


def test_runtime_feedback_changes_snapshot_and_reply_style(card, clock):
    async def go():
        rt = make_rt(card, clock)
        await rt.start()
        reply = await rt.handle_user_message("Слушай, говори короче, пожалуйста")
        assert reply.text
        snap = rt.snapshot()
        adapt = snap["adaptation"]
        assert adapt["style"]["target_length"] == int(220 * 0.72)
        assert adapt["events"][0]["signal"] == "length_down"
        assert "короче" in adapt["events"][0]["evidence"]
        assert "length_pinned" not in adapt["style"]  # в снимок не протекают служебные флаги
        assert adapt["pins"]["length"] is True

    run(go())


def test_runtime_proactive_off_blocks_tick_and_nudge_until_reset(card, clock):
    async def go():
        rt = make_rt(card, clock)
        await rt.start()
        await rt.handle_user_message("Не пиши мне первой, ладно?")
        assert rt.adaptation.params.triggers.enabled is False

        rt.state.needs.connection = 0.95
        clock.advance(2000)
        assert await rt.tick() == []

        with pytest.raises(AdaptationBlocked):
            await rt.nudge()

        await rt.reset_adaptation()
        assert rt.adaptation.params.triggers.enabled is True
        assert rt.adaptation.events == []
        assert rt.snapshot()["adaptation"]["style"]["target_length"] == 220

        messages = await rt.tick()
        assert len(messages) == 1
        assert messages[0].proactive is True

    run(go())


def test_adaptation_rules_shape_generated_text():
    style = {"target_length": 80, "emoji_rate": 0.0, "question_rate": 0.5}
    long_text = ("Это очень длинное предложение с эмодзи 😂 и продолжением. " * 10).strip()
    shaped = apply_style_rules(long_text, style)
    assert "😂" not in shaped
    assert len(shaped) <= max(int(80 * 1.8), 140)
    assert shaped.endswith(".") or shaped.endswith("…")


def test_feedback_does_not_become_interest_topic():
    async def go():
        engine = AdaptationEngine()
        await engine.observe_user_text("говори короче", now=1)
        assert "короче" not in engine.params.interests

    run(go())
