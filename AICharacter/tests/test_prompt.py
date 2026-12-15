from __future__ import annotations

from app.memory import Episode, Fact
from app.prompt import build_goals_block, build_messages, build_system_prompt
from app.state import FeltState, Temperament


def test_system_prompt_contains_character_and_state(card):
    state = FeltState.initial(card.temperament, now=1000)
    state.apply(valence=0.2, emotions={"joy": 0.4})
    prompt = build_system_prompt(card, state, now=1000)
    assert card.name in prompt
    assert "Настроение" in prompt
    assert "радость" in prompt.lower()
    assert "Никогда не говори, что ты ИИ" in prompt


def test_system_prompt_includes_memory_and_facts(card):
    state = FeltState.initial(card.temperament, now=1000)
    prompt = build_system_prompt(
        card,
        state,
        facts=[Fact(key="name", value="Аня", text="Пользователя зовут Аня.", created_at=1)],
        memories=[Episode(role="user", text="я люблю дождь", ts=900)],
        now=1000,
    )
    assert "Аня" in prompt
    assert "люблю дождь" in prompt


def test_proactive_hint_is_included(card):
    state = FeltState.initial(card.temperament, now=1000)
    prompt = build_system_prompt(card, state, proactive_hint="напиши первой", now=1000)
    assert "ИНИЦИАТИВА" in prompt
    assert "напиши первой" in prompt


def test_goals_block_renders_progress():
    from app.goals import Goal

    block = build_goals_block([Goal(title="Зин", description="осталось шесть разворотов", created_at=0)], now=3600)
    assert "Зин" in block
    assert "0%" in block


def test_style_and_interests_enter_prompt(card):
    state = FeltState.initial(card.temperament, now=1000)
    prompt = build_system_prompt(
        card,
        state,
        style={"target_length": 100, "emoji_rate": 0.0, "question_rate": 0.1},
        style_notes=["мягче"],
        interests=["гитара"],
        now=1000,
    )
    assert "ПОДСТРОЙКА ПОД СОБЕСЕДНИКА" in prompt
    assert "совсем коротко" in prompt
    assert "Эмодзи не используй" in prompt
    assert "мягче" in prompt
    assert "гитара" in prompt


def test_empty_style_block_is_omitted(card):
    state = FeltState.initial(card.temperament, now=1000)
    prompt = build_system_prompt(card, state, now=1000)
    assert "ПОДСТРОЙКА ПОД СОБЕСЕДНИКА" not in prompt


def test_build_messages_maps_roles(card):
    history = [
        Episode(role="user", text="привет", ts=1),
        Episode(role="character", text="привет", ts=2),
    ]
    messages = build_messages("system", history, "как дела?")
    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"
    assert messages[2]["role"] == "assistant"
    assert messages[3] == {"role": "user", "content": "как дела?"}
