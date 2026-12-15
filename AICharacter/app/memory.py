"""Память персонажа: факты (семантика) и эпизоды (эпизодическая память).

Хранилище абстрагировано протоколом `MemoryStore`. В комплекте:
* `InMemoryStore` — для тестов и экспериментов;
* `JsonMemoryStore` — простое персистентное хранилище (атомарная запись JSON).

Поиск эпизодов — гибридный скоринг без внешних зависимостей:
релевантность (лексическое пересечение) + свежесть + эмоциональная значимость
+ эмоциональная конгруэнтность текущему настроению.
"""

from __future__ import annotations

import asyncio
import json
import math
import os
import re
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Protocol

from pydantic import BaseModel, Field


# --------------------------------------------------------------------------- models
class Episode(BaseModel):
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:12])
    role: str  # "user" | "character"
    text: str
    ts: float
    valence: float = 0.0
    arousal: float = 0.0
    salience: float = 0.3
    proactive: bool = False
    tags: list[str] = Field(default_factory=list)


class Fact(BaseModel):
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:12])
    key: str
    value: str
    text: str
    confidence: float = 0.7
    source: str = "extracted"  # extracted | told | inferred | seed
    created_at: float
    last_used_at: float | None = None
    uses: int = 0


# ------------------------------------------------------------------------ tokenizer
_WORD_RE = re.compile(r"[a-zа-я0-9]+", re.IGNORECASE)

STOPWORDS: frozenset[str] = frozenset(
    """
    и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по только ее мне
    было вот от меня еще нет о из ему теперь когда даже ну вдруг ли если уже или ни быть был него
    до вас нибудь опять уж вам ведь там потом себя ничего ей может они тут где есть надо ней для
    мы тебя их чем была сам чтоб без будто чего раз тоже себе под будет ж тогда кто этот того
    потому этого какой совсем ним здесь эту сказать всех никогда сегодня можно при наконец два об
    другой хоть после над больше тот через эти нас про всего них какая много разве скажи три эту
    моя твоя свой свои твой наша ваш его её они оно мне мной тебе тобой очень просто такой такая
    такие вообще кстати вроде прямо почти снова опять теперь тогда значит как-то что-то
    the a an is are was were be been being to of and or in on at for with from by as it its this
    that these those i you he she we they me him her us them my your his our their do does did
    not no yes but if so just very too can could would should will shall may might have has had
    """.split()
)

QUESTION_WORDS = frozenset("что как почему зачем когда где кто какой какая какие куда откуда сколько чем".split())


def tokenize(text: str) -> list[str]:
    tokens = [t.lower().replace("ё", "е") for t in _WORD_RE.findall(text)]
    return [t for t in tokens if len(t) >= 3 and t not in STOPWORDS]


def content_tokens(text: str) -> list[str]:
    """Токены без стоп-слов и без вопросительных слов — для поиска по смыслу."""
    return [t for t in tokenize(text) if t not in QUESTION_WORDS][:24]


DEFAULT_MEMORY_WEIGHTS: dict[str, float] = {
    "relevance": 0.52,
    "recency": 0.22,
    "salience": 0.18,
    "congruence": 0.08,
}


def lexical_overlap(query_tokens: Iterable[str], text: str) -> float:
    q = set(query_tokens)
    if not q:
        return 0.0
    doc = set(tokenize(text))
    if not doc:
        return 0.0
    inter = q & doc
    if not inter:
        return 0.0
    # Доля найденных слов запроса + бонус за длинные совпадения.
    coverage = len(inter) / len(q)
    weight = sum(len(t) for t in inter) / max(1, sum(len(t) for t in q))
    return min(1.0, 0.7 * coverage + 0.5 * weight)


# ------------------------------------------------------------------ fact extraction
_NAME_RE = re.compile(r"\b(?:меня зовут|мо[её] имя|зови меня)\s+([А-ЯЁA-Zа-яёa-z][\wА-Яа-яЁё-]{1,24})", re.IGNORECASE)
_NAME_EN_RE = re.compile(r"\b(?:my name is|call me|i'm|i am)\s+([A-Z][a-z]{1,24})\b")
_AGE_RE = re.compile(r"\bмне\s+(\d{1,2})\s*(?:лет|года|год)\b", re.IGNORECASE)
_JOB_RE = re.compile(r"\bя\s+работаю\s+(?:в|на|у|как|в сфере|над)?\s*([^.!?;,\n]{2,60})", re.IGNORECASE)
_LIKE_RE = re.compile(r"\bя\s+(?:очень\s+)?(?:люблю|обожаю|фанат(?:ка)?|жить не могу без)\s+([^.!?;\n]{2,60})", re.IGNORECASE)
_HAVE_RE = re.compile(r"\bу меня есть\s+([^.!?;\n]{2,60})", re.IGNORECASE)
_LIVE_RE = re.compile(r"\bя\s+(?:живу|сейчас живу)\s+в\s+([^.!?;,\n]{2,40})", re.IGNORECASE)
_FROM_RE = re.compile(r"\bя\s+из\s+([^.!?;,\n]{2,40})", re.IGNORECASE)
_DISLIKE_RE = re.compile(r"\bя\s+(?:не люблю|ненавижу|терпеть не могу)\s+([^.!?;\n]{2,60})", re.IGNORECASE)
_LIKE_EN_RE = re.compile(r"\bi (?:really )?(?:love|like|adore)\s+([^.!?\n]{2,60})", re.IGNORECASE)
_JOB_EN_RE = re.compile(r"\bi work (?:as|at|in|for)?\s*([^.!?,\n]{2,60})", re.IGNORECASE)

# Слова, с которых не может начинаться содержательный объект («люблю, когда…»).
_BAD_OBJECT_STARTS = ("когда ", "если ", "чтобы ", "то ", "что ", "как ", "тебя", "его", "её", "ее", "их", "это")


def _clean_object(raw: str) -> str:
    val = raw.strip(" \t\"'«».,!?;:-—")
    val = re.sub(r"\s+", " ", val)
    return val[:80]


def _slug(value: str) -> str:
    return "-".join(tokenize(value))[:40] or "item"


def extract_facts(text: str, now: float | None = None) -> list[Fact]:
    """Достать из реплики пользователя устойчивые факты о нём."""
    ts = now if now is not None else time.time()
    facts: dict[str, Fact] = {}

    def add(key: str, value: str, template: str, confidence: float = 0.7) -> None:
        value = _clean_object(value)
        if len(value) < 2 and key != "age":
            return
        lower = value.lower()
        if any(lower.startswith(bad) for bad in _BAD_OBJECT_STARTS):
            return
        # Отсекаем слишком длинные «объекты», похожие на целое предложение.
        if len(value.split()) > 7:
            return
        facts[key] = Fact(
            key=key,
            value=value,
            text=template.format(value=value),
            confidence=confidence,
            source="extracted",
            created_at=ts,
        )

    m = _NAME_RE.search(text)
    if m:
        add("name", m.group(1), "Пользователя зовут {value}.", 0.95)
    else:
        m = _NAME_EN_RE.search(text)
        if m and m.group(1).lower() not in {"from", "here", "just", "not", "fine", "good", "ok", "tired"}:
            add("name", m.group(1), "Пользователя зовут {value}.", 0.85)

    m = _AGE_RE.search(text)
    if m:
        add("age", m.group(1), "Пользователю {value} лет.", 0.9)

    m = _JOB_RE.search(text)
    if m:
        add("job", m.group(1), "Пользователь работает: {value}.", 0.75)
    else:
        m = _JOB_EN_RE.search(text)
        if m:
            add("job", m.group(1), "Пользователь работает: {value}.", 0.7)

    for m in _LIKE_RE.finditer(text):
        obj = _clean_object(m.group(1))
        if obj:
            add("likes:" + _slug(obj), obj, "Пользователь любит {value}.", 0.75)
    m = _LIKE_EN_RE.search(text)
    if m:
        obj = _clean_object(m.group(1))
        if obj:
            add("likes:" + _slug(obj), obj, "Пользователь любит {value}.", 0.7)

    m = _DISLIKE_RE.search(text)
    if m:
        obj = _clean_object(m.group(1))
        if obj:
            add("dislikes:" + _slug(obj), obj, "Пользователь не любит {value}.", 0.75)

    m = _HAVE_RE.search(text)
    if m:
        obj = _clean_object(m.group(1))
        if obj:
            add("has:" + _slug(obj), obj, "У пользователя есть {value}.", 0.8)

    m = _LIVE_RE.search(text)
    if m:
        add("city", m.group(1), "Пользователь живёт в {value}.", 0.75)
    else:
        m = _FROM_RE.search(text)
        if m:
            add("origin", m.group(1), "Пользователь родом из {value}.", 0.7)

    return list(facts.values())


# --------------------------------------------------------------------------- store API
class MemoryStore(Protocol):
    async def add_episode(self, episode: Episode) -> Episode: ...
    async def add_fact(self, fact: Fact) -> Fact: ...
    async def recent(self, limit: int = 10, exclude_ids: set[str] | None = None) -> list[Episode]: ...
    async def search(self, query: str, limit: int = 5, now: float | None = None,
                     exclude_ids: set[str] | None = None, mood_valence: float = 0.0,
                     weights: dict[str, float] | None = None) -> list[Episode]: ...
    async def facts(self, limit: int = 30) -> list[Fact]: ...
    async def relevant_facts(self, query: str, limit: int = 6) -> list[Fact]: ...
    async def touch_facts(self, fact_ids: list[str], now: float | None = None) -> None: ...
    async def episode_count(self) -> int: ...
    async def fact_count(self) -> int: ...


@dataclass
class _MemoryCore:
    """Общая логика поиска и дедупликации для всех реализаций хранилища."""

    episodes: list[Episode] = field(default_factory=list)
    facts_by_key: dict[str, Fact] = field(default_factory=dict)
    max_episodes: int = 4000

    # --- episodes
    def store_episode(self, episode: Episode) -> Episode:
        self.episodes.append(episode)
        if len(self.episodes) > self.max_episodes:
            # Вытесняем самые незначимые эпизоды из старой половины, свежие не трогаем.
            self.episodes.sort(key=lambda e: e.ts)
            excess = len(self.episodes) - self.max_episodes
            old_half = self.episodes[: max(excess, len(self.episodes) // 2)]
            victims = {id(e) for e in sorted(old_half, key=lambda e: e.salience)[:excess]}
            self.episodes = [e for e in self.episodes if id(e) not in victims]
        return episode

    def recent_episodes(self, limit: int, exclude_ids: set[str] | None = None) -> list[Episode]:
        excl = exclude_ids or set()
        items = [e for e in self.episodes if e.id not in excl]
        items.sort(key=lambda e: e.ts)
        return items[-limit:]

    def search_episodes(
        self,
        query: str,
        limit: int,
        now: float | None,
        exclude_ids: set[str] | None = None,
        mood_valence: float = 0.0,
        weights: dict[str, float] | None = None,
    ) -> list[Episode]:
        excl = exclude_ids or set()
        ts_now = now if now is not None else time.time()
        q_tokens = content_tokens(query)
        w = dict(DEFAULT_MEMORY_WEIGHTS)
        if weights:
            for key in w:
                if key in weights:
                    w[key] = max(0.0, float(weights[key]))
        scored: list[tuple[float, Episode]] = []
        for ep in self.episodes:
            if ep.id in excl:
                continue
            if ep.role == "user" and len(tokenize(ep.text)) < 1:
                continue
            relevance = lexical_overlap(q_tokens, ep.text) if q_tokens else 0.0
            age = max(0.0, ts_now - ep.ts)
            recency = math.exp(-age / (3 * 3600.0))  # 3 часа — характерное время
            congruence = 1.0 - abs(ep.valence - mood_valence) / 2.0
            score = (
                w["relevance"] * relevance
                + w["recency"] * recency
                + w["salience"] * ep.salience
                + w["congruence"] * congruence
            )
            if relevance <= 0.0 and ep.salience < 0.6:
                continue
            scored.append((score, ep))
        scored.sort(key=lambda p: p[0], reverse=True)
        return [ep for _, ep in scored[:limit]]

    # --- facts
    def store_fact(self, fact: Fact) -> Fact:
        existing = self.facts_by_key.get(fact.key)
        if existing is not None:
            existing.value = fact.value
            existing.text = fact.text
            existing.confidence = min(1.0, max(existing.confidence, fact.confidence) + 0.05)
            existing.source = fact.source
            return existing
        self.facts_by_key[fact.key] = fact
        return fact

    def all_facts_sorted(self, limit: int) -> list[Fact]:
        items = list(self.facts_by_key.values())
        items.sort(key=lambda f: (f.confidence, f.uses, f.created_at), reverse=True)
        return items[:limit]

    def facts_for_query(self, query: str, limit: int) -> list[Fact]:
        q_tokens = content_tokens(query)
        items = list(self.facts_by_key.values())
        if q_tokens:
            items.sort(key=lambda f: (lexical_overlap(q_tokens, f.text) * 2 + f.confidence), reverse=True)
        else:
            items.sort(key=lambda f: (f.confidence, f.created_at), reverse=True)
        return items[:limit]

    def touch(self, fact_ids: list[str], now: float | None) -> None:
        ts = now if now is not None else time.time()
        ids = set(fact_ids)
        for fact in self.facts_by_key.values():
            if fact.id in ids:
                fact.last_used_at = ts
                fact.uses += 1


class InMemoryStore:
    """Хранилище в оперативной памяти. По умолчанию пустое, можно засеять."""

    def __init__(
        self,
        episodes: list[Episode] | None = None,
        facts: list[Fact] | None = None,
        max_episodes: int = 4000,
    ) -> None:
        self._core = _MemoryCore(max_episodes=max_episodes)
        for ep in episodes or []:
            self._core.store_episode(ep)
        for fact in facts or []:
            self._core.store_fact(fact)
        self._lock = asyncio.Lock()

    async def add_episode(self, episode: Episode) -> Episode:
        async with self._lock:
            return self._core.store_episode(episode)

    async def add_fact(self, fact: Fact) -> Fact:
        async with self._lock:
            return self._core.store_fact(fact)

    async def recent(self, limit: int = 10, exclude_ids: set[str] | None = None) -> list[Episode]:
        async with self._lock:
            return self._core.recent_episodes(limit, exclude_ids)

    async def search(self, query: str, limit: int = 5, now: float | None = None,
                     exclude_ids: set[str] | None = None, mood_valence: float = 0.0,
                     weights: dict[str, float] | None = None) -> list[Episode]:
        async with self._lock:
            return self._core.search_episodes(query, limit, now, exclude_ids, mood_valence, weights)

    async def facts(self, limit: int = 30) -> list[Fact]:
        async with self._lock:
            return self._core.all_facts_sorted(limit)

    async def relevant_facts(self, query: str, limit: int = 6) -> list[Fact]:
        async with self._lock:
            return self._core.facts_for_query(query, limit)

    async def touch_facts(self, fact_ids: list[str], now: float | None = None) -> None:
        async with self._lock:
            self._core.touch(fact_ids, now)

    async def episode_count(self) -> int:
        async with self._lock:
            return len(self._core.episodes)

    async def fact_count(self) -> int:
        async with self._lock:
            return len(self._core.facts_by_key)


class JsonMemoryStore(InMemoryStore):
    """Персистентная версия: атомарно сохраняет JSON после каждого изменения."""

    def __init__(self, path: Path, **kwargs) -> None:
        self.path = Path(path)
        episodes: list[Episode] = []
        facts: list[Fact] = []
        if self.path.is_file():
            try:
                raw = json.loads(self.path.read_text(encoding="utf-8"))
                episodes = [Episode.model_validate(e) for e in raw.get("episodes", [])]
                facts = [Fact.model_validate(f) for f in raw.get("facts", [])]
            except Exception:
                # Повреждённый файл не должен ронять персонажа.
                episodes, facts = [], []
        super().__init__(episodes=episodes, facts=facts, **kwargs)

    async def _flush(self) -> None:
        payload = {
            "episodes": [e.model_dump() for e in self._core.episodes],
            "facts": [f.model_dump() for f in self._core.facts_by_key.values()],
        }
        await asyncio.to_thread(self._write, payload)

    def _write(self, payload: dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, self.path)

    async def add_episode(self, episode: Episode) -> Episode:
        async with self._lock:
            stored = self._core.store_episode(episode)
        await self._flush()
        return stored

    async def add_fact(self, fact: Fact) -> Fact:
        async with self._lock:
            stored = self._core.store_fact(fact)
        await self._flush()
        return stored

    async def touch_facts(self, fact_ids: list[str], now: float | None = None) -> None:
        async with self._lock:
            self._core.touch(fact_ids, now)
        await self._flush()
