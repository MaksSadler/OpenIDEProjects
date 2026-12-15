from __future__ import annotations

import random

import pytest

from app.goals import MissingYouTrigger, TriggerEngine
from app.llm import MockLLM
from app.memory import InMemoryStore
from app.runtime import CharacterRuntime, sanitize


def make_runtime(card, clock, *, probability: float = 1.0) -> CharacterRuntime:
    engine = TriggerEngine(
        triggers=[MissingYouTrigger()],
        proactive_min_gap=0.0,
        probability=probability,
        rng=random.Random(3),
    )
    return CharacterRuntime(
        card,
        MockLLM(seed=2),
        InMemoryStore(),
        clock=clock,
        rng=random.Random(7),
        trigger_engine=engine,
        save_every=0.0,
    )


async def test_user_message_produces_reply_and_memory(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()

    reply = await rt.handle_user_message("Привет! Я так устал сегодня, но рад тебя видеть")
    assert reply.text
    assert reply.proactive is False
    assert await rt.memory.episode_count() == 2
    assert rt.interactions == 1
    assert rt.last_user_ts == clock.now


async def test_praise_changes_felt_state(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    joy_before = rt.state.emotions["joy"]

    await rt.handle_user_message("Ты молодец, спасибо тебе большое!")
    assert rt.state.emotions["joy"] > joy_before
    assert rt.state.needs.connection < 0.35


async def test_insult_makes_character_upset(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    before = rt.state.mood.valence

    await rt.handle_user_message("Ты глупая и бесишь меня")
    assert rt.state.mood.valence < before
    assert rt.state.emotions["anger"] > 0.1


async def test_personal_fact_is_remembered(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    await rt.handle_user_message("Меня зовут Аня, я люблю дождь")
    facts = await rt.memory.facts()
    assert any(f.key == "name" and f.value == "Аня" for f in facts)
    assert any(f.key.startswith("likes:") for f in facts)
    assert rt.fact_count >= 2


async def test_no_proactive_message_while_conversation_is_active(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    await rt.handle_user_message("привет")
    messages = await rt.tick()
    assert messages == []


async def test_proactive_message_after_long_silence(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    await rt.handle_user_message("привет")

    rt.state.needs.connection = 0.95
    rt.last_proactive_ts = None
    clock.advance(1000)

    messages = await rt.tick()
    assert len(messages) == 1
    assert messages[0].proactive is True
    assert messages[0].kind == "missing_you"
    assert rt.last_proactive_ts == clock.now
    assert rt.state.needs.connection < 0.95


async def test_manual_nudge_generates_initiative(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    reply = await rt.nudge(hint="спроси про его день", kind="manual")
    assert reply.proactive is True
    assert reply.text
    assert rt.last_proactive_ts == clock.now
    assert await rt.memory.episode_count() == 1


async def test_state_persists_and_restores(tmp_path, card, clock):
    from app.persistence import JsonStateStore

    store = JsonStateStore(tmp_path / "state.json")
    rt = CharacterRuntime(
        card, MockLLM(), InMemoryStore(), state_store=store, clock=clock, save_every=0.0
    )
    await rt.start()
    await rt.handle_user_message("Ты классная!")
    await rt.save(force=True)

    rt2 = CharacterRuntime(
        card, MockLLM(), InMemoryStore(), state_store=store, clock=clock, save_every=0.0
    )
    await rt2.start()
    assert rt2.interactions == 1
    assert rt2.last_user_ts == rt.last_user_ts
    assert abs(rt2.state.mood.valence - rt.state.mood.valence) < 1e-6


async def test_snapshot_shape(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    await rt.handle_user_message("привет")
    snap = rt.snapshot()
    assert snap["character"]["name"] == card.name
    assert "mood_label" in snap["state"]
    assert isinstance(snap["goals"], list)
    assert snap["goals"][0]["title"] == "Дорисовать зин"
    assert snap["stats"]["interactions"] == 1


async def test_empty_message_rejected(card, clock):
    rt = make_runtime(card, clock)
    await rt.start()
    with pytest.raises(ValueError):
        await rt.handle_user_message("   ")


def test_sanitize_strips_role_prefix_and_quotes():
    assert sanitize("Лина: Привет, как ты?", "Лина") == "Привет, как ты?"
    assert sanitize('"Привет"') == "Привет"
    assert sanitize("Ассистент: ответ") == "ответ"
