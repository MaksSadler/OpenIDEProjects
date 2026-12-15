from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path


class JsonStateStore:
    """Сохраняет «снимок жизни» персонажа (состояние, цели, таймеры) в JSON."""

    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    async def load(self) -> dict:
        if not self.path.is_file():
            return {}
        try:
            return await asyncio.to_thread(self._read)
        except Exception:
            return {}

    def _read(self) -> dict:
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        return raw if isinstance(raw, dict) else {}

    async def save(self, payload: dict) -> None:
        await asyncio.to_thread(self._write, payload)

    def _write(self, payload: dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, self.path)
