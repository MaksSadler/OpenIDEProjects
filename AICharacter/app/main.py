"""FastAPI-слой: HTTP API + WebSocket + раздача веб-интерфейса."""

from __future__ import annotations

import asyncio
import logging
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .adaptation import LIMITS as ADAPTATION_LIMITS
from .adaptation import AdaptationBlocked, AdaptationEngine
from .character import load_character
from .config import BASE_DIR, Settings
from .llm import build_llm
from .memory import JsonMemoryStore
from .persistence import JsonStateStore
from .runtime import CharacterRuntime, ChatReply

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger("app")

WEB_DIR = BASE_DIR / "web"

settings = Settings.from_env()
runtime: CharacterRuntime | None = None
_settings = settings


class ConnectionManager:
    def __init__(self) -> None:
        self.active: set[WebSocket] = set()

    async def connect(self, ws: WebSocket) -> None:
        await ws.accept()
        self.active.add(ws)

    def disconnect(self, ws: WebSocket) -> None:
        self.active.discard(ws)

    async def send(self, ws: WebSocket, payload: dict) -> bool:
        try:
            await ws.send_json(payload)
            return True
        except Exception:
            self.disconnect(ws)
            return False

    async def broadcast(self, payload: dict) -> None:
        for ws in list(self.active):
            await self.send(ws, payload)


manager = ConnectionManager()


def _reply_payload(reply: ChatReply) -> dict:
    return {
        "type": "message",
        "id": uuid.uuid4().hex[:12],
        "role": "character",
        "text": reply.text,
        "ts": reply.ts,
        "proactive": reply.proactive,
        "kind": reply.kind,
    }


def get_runtime() -> CharacterRuntime:
    if runtime is None:
        raise HTTPException(status_code=503, detail="Персонаж ещё не запущен")
    return runtime


async def _ticker(app_runtime: CharacterRuntime, tick_interval: float) -> None:
    """Фоновая «жизнь»: тикает состояние и рассылает проактивные сообщения."""
    counter = 0
    while True:
        await asyncio.sleep(tick_interval)
        try:
            replies = await app_runtime.tick()
            for reply in replies:
                await manager.broadcast(_reply_payload(reply))
            counter += 1
            if replies or counter % 3 == 0:
                await manager.broadcast({"type": "state", "state": app_runtime.snapshot()})
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Ошибка в тике персонажа")


@asynccontextmanager
async def lifespan(app: FastAPI):
    global runtime
    cfg = _settings
    card = load_character(cfg.character_file)
    data_dir = cfg.data_dir
    logger.info("Запуск персонажа %s (характер: %s)", card.name, cfg.character_file)

    memory = JsonMemoryStore(data_dir / "memory.json")
    state_store = JsonStateStore(data_dir / "state.json")
    adaptation_store = JsonStateStore(data_dir / "adaptation.json")
    adaptation = AdaptationEngine(adaptation_store)
    llm = build_llm(cfg)
    rt = CharacterRuntime(
        card,
        llm,
        memory,
        state_store=state_store,
        adaptation=adaptation,
        proactive_min_gap=cfg.proactive_min_gap,
        temperature=cfg.llm_temperature,
        max_tokens=cfg.llm_max_tokens,
        language=cfg.language,
    )
    await rt.start()
    runtime = rt
    app.state.runtime = rt

    ticker_task = asyncio.create_task(_ticker(rt, cfg.tick_interval), name="character-ticker")
    try:
        yield
    finally:
        ticker_task.cancel()
        try:
            await ticker_task
        except (asyncio.CancelledError, Exception):
            pass
        await rt.save(force=True)
        await rt.adaptation.save(force=True)
        aclose = getattr(llm, "aclose", None)
        if aclose is not None:
            await aclose()
        runtime = None


app = FastAPI(title="ai-character-engine", version="0.1.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=str(WEB_DIR)), name="static")


class MessageIn(BaseModel):
    text: str = Field(min_length=1, max_length=4000)


class NudgeIn(BaseModel):
    hint: str | None = Field(default=None, max_length=500)
    kind: str = Field(default="manual", max_length=40)


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/api/state")
async def api_state() -> dict:
    return get_runtime().snapshot()


@app.get("/api/character")
async def api_character() -> dict:
    return get_runtime().card.model_dump()


@app.get("/api/memory")
async def api_memory(limit: int = 20) -> dict:
    """Отладочный взгляд в память персонажа."""
    rt = get_runtime()
    episodes = await rt.memory.recent(limit=limit)
    facts = await rt.memory.facts(limit=50)
    return {
        "episodes": [e.model_dump() for e in episodes],
        "facts": [f.model_dump() for f in facts],
    }


@app.post("/api/message")
async def api_message(payload: MessageIn) -> dict:
    """HTTP-дублёр WebSocket — удобно для curl и интеграций."""
    rt = get_runtime()
    reply = await rt.handle_user_message(payload.text)
    data = _reply_payload(reply)
    await manager.broadcast(data)
    await manager.broadcast({"type": "state", "state": rt.snapshot()})
    return data


@app.post("/api/nudge")
async def api_nudge(payload: NudgeIn | None = None) -> dict:
    """Демо-кнопка «напиши первой»: инициатива вне расписания триггеров."""
    rt = get_runtime()
    hint = payload.hint if payload else None
    kind = (payload.kind if payload and payload.kind else "manual") or "manual"
    try:
        reply = await rt.nudge(hint, kind)
    except AdaptationBlocked as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    data = _reply_payload(reply)
    await manager.broadcast(data)
    await manager.broadcast({"type": "state", "state": rt.snapshot()})
    return data


@app.get("/api/adaptation")
async def api_adaptation() -> dict:
    """Текущие адаптированные параметры и журнал: какие данные изменили поведение."""
    rt = get_runtime()
    params = rt.adaptation.params.model_dump()
    events = [e.model_dump() for e in rt.adaptation.events]
    return {"params": params, "events": events, "limits": ADAPTATION_LIMITS}


@app.post("/api/adaptation/reset")
async def api_adaptation_reset() -> dict:
    """Сброс адаптации к начальным параметрам (журнал изменений очищается)."""
    rt = get_runtime()
    await rt.reset_adaptation()
    state = rt.snapshot()
    await manager.broadcast({"type": "state", "state": state})
    return {"ok": True, "state": state}


@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket) -> None:
    rt = get_runtime()
    await manager.connect(ws)
    try:
        await manager.send(ws, {"type": "init", "state": rt.snapshot()})
        while True:
            raw = await ws.receive_json()
            if not isinstance(raw, dict):
                continue
            mtype = raw.get("type")
            if mtype == "message":
                text = str(raw.get("text", "")).strip()
                if not text:
                    await manager.send(ws, {"type": "error", "message": "Пустое сообщение"})
                    continue
                if len(text) > 4000:
                    text = text[:4000]
                await manager.broadcast({"type": "typing", "on": True})
                try:
                    reply = await rt.handle_user_message(text)
                finally:
                    await manager.broadcast({"type": "typing", "on": False})
                await manager.broadcast(_reply_payload(reply))
                await manager.broadcast({"type": "state", "state": rt.snapshot()})
            elif mtype == "ping":
                await manager.send(ws, {"type": "pong"})
            elif mtype == "refresh":
                await manager.send(ws, {"type": "state", "state": rt.snapshot()})
    except WebSocketDisconnect:
        manager.disconnect(ws)
    except Exception:
        logger.exception("Ошибка WebSocket-сессии")
        manager.disconnect(ws)
