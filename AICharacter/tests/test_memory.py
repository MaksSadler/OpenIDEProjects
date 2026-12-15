from __future__ import annotations

import asyncio

from app.memory import (
    Episode,
    InMemoryStore,
    JsonMemoryStore,
    extract_facts,
    lexical_overlap,
    tokenize,
)


def test_tokenize_strips_stopwords_and_short_words():
    tokens = tokenize("Я очень люблю кофе по утрам")
    assert "кофе" in tokens
    assert "утрам" in tokens
    assert "очень" not in tokens
    assert "я" not in tokens


def test_extract_name_and_age():
    facts = {f.key: f for f in extract_facts("Привет, меня зовут Аня, мне 24 года", now=100)}
    assert facts["name"].value == "Аня"
    assert facts["age"].value == "24"
    assert "Аня" in facts["name"].text


def test_extract_likes_and_possession():
    facts = {f.key: f for f in extract_facts("Я обожаю старые фильмы, у меня есть кот Марс", now=100)}
    assert any(k.startswith("likes:") for k in facts)
    assert any(k.startswith("has:") for k in facts)


def test_extract_does_not_swallow_whole_sentence():
    facts = extract_facts("Я люблю когда идёт дождь и пахнет мокрым асфальтом", now=100)
    assert facts == []


def test_fact_dedup_updates_confidence():
    async def run():
        store = InMemoryStore()
        from app.memory import Fact

        first = Fact(key="name", value="Аня", text="Пользователя зовут Аня.", confidence=0.8, created_at=1)
        second = Fact(key="name", value="Анна", text="Пользователя зовут Анна.", confidence=0.9, created_at=2)
        await store.add_fact(first)
        await store.add_fact(second)
        facts = await store.facts()
        assert len(facts) == 1
        assert facts[0].value == "Анна"
        assert facts[0].confidence >= 0.9

    asyncio.run(run())


def test_search_prefers_relevant_episode():
    async def run():
        store = InMemoryStore()
        await store.add_episode(Episode(role="user", text="Вчера пил кофе с корицей и читал", ts=1000, salience=0.3))
        await store.add_episode(Episode(role="user", text="Ненавижу понедельники на работе", ts=2000, salience=0.3))
        found = await store.search("расскажи про кофе", limit=2, now=2100)
        assert found
        assert "кофе" in found[0].text

    asyncio.run(run())


def test_recent_returns_chronological_order():
    async def run():
        store = InMemoryStore()
        for i in range(5):
            await store.add_episode(Episode(role="user", text=f"сообщение {i}", ts=float(i)))
        recent = await store.recent(limit=3)
        assert [e.text for e in recent] == ["сообщение 2", "сообщение 3", "сообщение 4"]

    asyncio.run(run())


def test_lexical_overlap_scores_partial_matches():
    assert lexical_overlap(["кофе", "дождь"], "я люблю кофе") > 0
    assert lexical_overlap(["кофе"], "совсем про другое") == 0


def test_json_store_persists_between_instances(tmp_path):
    async def run():
        path = tmp_path / "memory.json"
        store = JsonMemoryStore(path)
        await store.add_episode(Episode(role="user", text="люблю дождь", ts=5.0))
        from app.memory import Fact

        await store.add_fact(Fact(key="likes:дождь", value="дождь", text="Пользователь любит дождь.", created_at=5.0))
        assert path.is_file()

        restored = JsonMemoryStore(path)
        assert await restored.episode_count() == 1
        assert await restored.fact_count() == 1
        episodes = await restored.recent()
        assert episodes[0].text == "люблю дождь"

    asyncio.run(run())


def test_json_store_survives_corrupted_file(tmp_path):
    path = tmp_path / "memory.json"
    path.write_text("{not json", encoding="utf-8")
    store = JsonMemoryStore(path)
    assert asyncio.run(store.episode_count()) == 0
