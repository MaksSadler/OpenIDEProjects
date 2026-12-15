from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _load_dotenv(path: Path) -> None:
    """Минимальный загрузчик .env, чтобы не тянуть зависимость."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def _env_float(name: str, default: float) -> float:
    raw = os.environ.get(name)
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def _resolve(value: str) -> Path:
    p = Path(value)
    return p if p.is_absolute() else BASE_DIR / p


@dataclass(slots=True)
class Settings:
    llm_provider: str
    llm_base_url: str
    llm_api_key: str
    llm_model: str
    llm_temperature: float
    llm_max_tokens: int
    character_file: Path
    language: str
    tick_interval: float
    proactive_min_gap: float
    data_dir: Path

    @classmethod
    def from_env(cls, env_file: Path | None = None) -> "Settings":
        _load_dotenv(env_file or BASE_DIR / ".env")
        return cls(
            llm_provider=os.environ.get("LLM_PROVIDER", "mock").strip().lower(),
            llm_base_url=os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/"),
            llm_api_key=os.environ.get("LLM_API_KEY", ""),
            llm_model=os.environ.get("LLM_MODEL", "gpt-4o-mini"),
            llm_temperature=_env_float("LLM_TEMPERATURE", 0.85),
            llm_max_tokens=_env_int("LLM_MAX_TOKENS", 300),
            character_file=_resolve(os.environ.get("CHARACTER_FILE", "characters/lina.json")),
            language=os.environ.get("LANGUAGE", "ru"),
            tick_interval=_env_float("TICK_INTERVAL", 1.0),
            proactive_min_gap=_env_float("PROACTIVE_MIN_GAP", 600.0),
            data_dir=_resolve(os.environ.get("DATA_DIR", "data")),
        )
