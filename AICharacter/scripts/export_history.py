#!/usr/bin/env python
"""Выгрузка истории диалогов OpenCode в читаемые файлы.

Читает локальную базу OpenCode (SQLite) через backup API (безопасно для живой БД)
и сохраняет по каждому диалогу выбранного рабочего пространства:

    history/<NN>-<slug>/dialog.md      — читаемая стенограмма по шагам
    history/<NN>-<slug>/actions.jsonl  — машиночитаемый журнал (тексты, reasoning,
                                          вызовы инструментов с параметрами и выводом)
    history/meta.json                  — паспорт выгрузки: порядок диалогов,
                                          статистика, прочие сессии (без содержимого)

Только стандартная библиотека. Запуск:

    .\\.venv\\Scripts\\python.exe scripts\\export_history.py
    .\\.venv\\Scripts\\python.exe scripts\\export_history.py --db <path> --workspace <dir> --out history
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = Path(os.environ.get("OPENCODE_DB", "")) if os.environ.get("OPENCODE_DB") else (
    Path.home() / ".local" / "share" / "opencode" / "opencode.db"
)

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")
C1_RE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")

UNAVAILABLE = [
    "Системные промпты и окружение, отправлявшиеся модели, база OpenCode не хранит как сообщения "
    "(остаются только служебные уведомления о смене инструкций/даты).",
    "Reasoning-трейсы модели сохранены в actions.jsonl (kind=reasoning), но не выводятся в dialog.md.",
    "События после момента снимка БД (включая финальный ответ на запрос о выгрузке и шаги после "
    "снимка) в автоматический экспорт не попадают; финальный ответ сохранён вручную в "
    "01-ai-character/final-answer-04.md.",
    "Логи фоновых shell-заданий лежат вне БД (каталог .local/share/opencode/shell) и в выгрузку "
    "не входят; в actions.jsonl попадают только результаты вызовов shell из сессии.",
    "Диалоги по другим проектам в выгрузку не включены (их метаданные перечислены в meta.json → "
    "other_sessions). Книга/панель OpenCode как отдельный артефакт недоступна — только эта БД.",
]


# --------------------------------------------------------------------------- utils
def iso(ms: float | int | None) -> str:
    if not ms:
        return ""
    return dt.datetime.fromtimestamp(ms / 1000).astimezone().isoformat(timespec="seconds")


def human(ms: float | int | None) -> str:
    if not ms:
        return "—"
    return dt.datetime.fromtimestamp(ms / 1000).strftime("%Y-%m-%d %H:%M:%S")


def slugify(name: str) -> str:
    s = re.sub(r"(?<!^)(?=[A-Z])", "-", name).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "session"


def clean_text(text: str, limit: int | None = None) -> str:
    text = ANSI_RE.sub("", text or "").replace("\r\n", "\n").replace("\r", "\n")
    text = C1_RE.sub("", text).strip()
    if limit is not None and len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return text


def one_line(text: str, limit: int) -> str:
    text = re.sub(r"\s+", " ", clean_text(text))
    if len(text) > limit:
        return text[: limit - 1].rstrip() + "…"
    return text


def norm_dir(value: str) -> str:
    return os.path.normcase(os.path.abspath(value)).replace("\\", "/").rstrip("/")


def backup_database(src: Path, dst: Path, retries: int = 5) -> None:
    """Сделать консистентный снимок живой SQLite-базы через backup API."""
    uri = src.resolve().as_posix()
    last_error: Exception | None = None
    for attempt in range(retries):
        try:
            if dst.exists():
                dst.unlink()
            source = sqlite3.connect(f"file:{uri}?mode=ro", uri=True)
            target = sqlite3.connect(str(dst))
            try:
                with target:
                    source.backup(target, pages=200)
            finally:
                target.close()
                source.close()
            check = sqlite3.connect(str(dst))
            try:
                check.execute("select count(*) from session_v2").fetchone()
            finally:
                check.close()
            return
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            time.sleep(0.8 * (attempt + 1))
    raise SystemExit(f"Не удалось прочитать базу OpenCode {src}: {last_error}")


def load_parts(con: sqlite3.Connection, session_id: str) -> dict[str, list[sqlite3.Row]]:
    rows = con.execute(
        "select message_id, ordinal, type, call_id, data from session_part "
        "where session_id=? order by message_id, ordinal",
        (session_id,),
    ).fetchall()
    by_msg: dict[str, list[sqlite3.Row]] = {}
    for row in rows:
        by_msg.setdefault(row["message_id"], []).append(row)
    return by_msg


def tool_view(part: sqlite3.Row) -> dict:
    data = json.loads(part["data"])
    state = data.get("state") or {}
    output_parts: list[str] = []
    for item in state.get("content") or []:
        if isinstance(item, dict) and item.get("type") == "text":
            output_parts.append(item.get("text", ""))
        elif isinstance(item, str):
            output_parts.append(item)
    return {
        "tool": data.get("name", "?"),
        "call_id": data.get("id") or part["call_id"] or "",
        "status": state.get("status", "unknown"),
        "input": state.get("input") or {},
        "output": "\n".join(output_parts).strip(),
        "error": state.get("error") or data.get("error"),
        "time": state.get("time") or data.get("time") or {},
        "truncated": bool(state.get("truncated")),
        "raw": data,
    }


def describe_tool(tv: dict) -> tuple[str, str]:
    """Короткая строка «что сделал» и выдержка результата для dialog.md."""
    tool = tv["tool"]
    inp = tv["input"]
    status = tv["status"]
    if tool == "shell":
        what = f"`shell`: `{one_line(str(inp.get('command', '')), 220)}`"
    elif tool == "write":
        content = str(inp.get("content", ""))
        what = f"`write`: `{inp.get('path', '?')}` ({len(content)} симв.)"
    elif tool == "edit":
        what = (
            f"`edit`: `{inp.get('path', '?')}` — "
            f"«{one_line(str(inp.get('oldString', '')), 60)}» → «{one_line(str(inp.get('newString', '')), 60)}»"
        )
    elif tool == "read":
        what = f"`read`: `{inp.get('path', inp.get('file', '?'))}`"
    elif tool == "execute":
        what = f"`execute`: `{one_line(str(inp.get('code', '')), 180)}`"
    elif tool == "edit" or tool == "apply_patch":
        what = f"`{tool}`: {one_line(json.dumps(inp, ensure_ascii=False), 180)}"
    else:
        what = f"`{tool}`: {one_line(json.dumps(inp, ensure_ascii=False), 180)}"

    note = ""
    if status != "completed":
        note = f" ⚠ статус: {status}"
        if tv["error"]:
            note += f" — {one_line(str(tv['error']), 120)}"
    elif tool in {"shell", "execute"}:
        snippet = one_line(tv["output"], 170)
        if snippet:
            note = f" → {snippet}"
    if tv["truncated"]:
        note += " [вывод усечён инструментом]"
    return what, note


# ------------------------------------------------------------------- export one
def export_session(con: sqlite3.Connection, sess: sqlite3.Row, out_root: Path, order: int, workspace: Path) -> dict:
    sid = sess["id"]
    slug = slugify(Path(sess["directory"]).name)
    folder_name = f"{order:02d}-{slug}"
    out_dir = out_root / folder_name
    out_dir.mkdir(parents=True, exist_ok=True)

    messages = con.execute(
        "select id, type, seq, time_created, time_updated, data from session_message "
        "where session_id=? order by seq",
        (sid,),
    ).fetchall()
    parts = load_parts(con, sid)

    records: list[str] = []
    stats = {
        "messages": len(messages),
        "user_messages": 0,
        "assistant_texts": 0,
        "tool_calls": 0,
        "tool_errors": 0,
        "reasoning_parts": 0,
        "synthetic_events": 0,
    }

    # ------------------------------------------------------------- jsonl records
    for m in messages:
        mtype = m["type"]
        data = json.loads(m["data"])
        ts = iso(data.get("time", {}).get("created") or m["time_created"])
        base = {"seq": m["seq"], "ts": ts, "message_id": m["id"]}
        if mtype == "user":
            stats["user_messages"] += 1
            records.append(json.dumps({**base, "role": "user", "kind": "user_message", "text": data.get("text", "")},
                                      ensure_ascii=False))
        elif mtype == "assistant":
            for p in parts.get(m["id"], []):
                pd = json.loads(p["data"])
                if p["type"] == "text":
                    stats["assistant_texts"] += 1
                    records.append(json.dumps({**base, "role": "assistant", "kind": "text", "text": pd.get("text", "")},
                                              ensure_ascii=False))
                elif p["type"] == "reasoning":
                    stats["reasoning_parts"] += 1
                    records.append(json.dumps({**base, "role": "assistant", "kind": "reasoning",
                                               "text": pd.get("text", "")}, ensure_ascii=False))
                elif p["type"] == "tool":
                    tv = tool_view(p)
                    stats["tool_calls"] += 1
                    if tv["status"] not in {"completed", "running"} or tv["error"]:
                        stats["tool_errors"] += 1
                    records.append(json.dumps({
                        **base, "role": "assistant", "kind": "tool_call",
                        "tool": tv["tool"], "call_id": tv["call_id"], "status": tv["status"],
                        "input": tv["input"], "output": tv["output"], "error": tv["error"],
                        "truncated": tv["truncated"],
                    }, ensure_ascii=False))
        elif mtype == "synthetic":
            stats["synthetic_events"] += 1
            records.append(json.dumps({**base, "role": "system", "kind": "synthetic_event",
                                       "metadata": data.get("metadata", {}),
                                       "text": clean_text(data.get("text", ""), 4000)}, ensure_ascii=False))
        else:
            records.append(json.dumps({**base, "role": "system", "kind": "meta_event", "event_type": mtype,
                                       "data": data}, ensure_ascii=False))

    (out_dir / "actions.jsonl").write_text("\n".join(records) + "\n", encoding="utf-8")

    # ---------------------------------------------------------------- dialog.md
    model_raw = sess["model"] or ""
    try:
        model_data = json.loads(model_raw)
        model_label = f"{model_data.get('providerID', '?')}/{model_data.get('id', '?')}"
        if model_data.get("variant"):
            model_label += f" ({model_data['variant']})"
    except Exception:  # noqa: BLE001
        model_label = model_raw or "—"

    lines: list[str] = []
    lines.append(f"# Диалог {order:02d} — {sess['title'] or 'без названия'}")
    lines.append("")
    lines.append(f"- **Порядок:** {order} из диалогов по проекту")
    lines.append(f"- **Сессия OpenCode:** `{sid}`")
    lines.append(f"- **Рабочая папка:** `{sess['directory']}`")
    lines.append(f"- **Модель:** `{model_label}`, агент `{sess['agent'] or '—'}`")
    lines.append(f"- **Начало:** {human(sess['time_created'])} · **последнее обновление:** {human(sess['time_updated'])}")
    lines.append(
        f"- **Объём:** {stats['messages']} сообщений, {stats['user_messages']} реплик пользователя, "
        f"{stats['assistant_texts']} текстовых ответов, {stats['tool_calls']} вызовов инструментов "
        f"(из них с ошибкой/незавершённых: {stats['tool_errors']})"
    )
    lines.append(f"- **Машинный журнал:** [actions.jsonl](actions.jsonl) — все тексты, reasoning и вызовы инструментов")
    lines.append("")
    lines.append("> В `dialog.md` — читаемая стенограмма: реплики, шаги инструментов и ответы. "
                 "Полные параметры и вывод инструментов, а также reasoning-трейсы — в `actions.jsonl`.")
    lines.append("")
    lines.append("---")
    lines.append("")

    turn_no = 0
    step_total = 0
    # сообщения, сгруппированные после очередной реплики пользователя
    pending: list[sqlite3.Row] = []

    def flush_block() -> None:
        nonlocal step_total
        if not pending:
            return
        blocks: list[tuple[str, object]] = []
        for m in pending:
            mdata = json.loads(m["data"])
            mtype = m["type"]
            if mtype == "assistant":
                for p in parts.get(m["id"], []):
                    pd = json.loads(p["data"])
                    blocks.append((p["type"], (m, p, pd)))
            elif mtype == "synthetic":
                blocks.append(("synthetic", (m, mdata)))
            elif mtype in {"system", "location-switched", "idle"}:
                blocks.append(("meta", (m, mtype, mdata)))

        tool_lines: list[tuple[int, str, str]] = []
        emitted_text = False
        for kind, obj in blocks:
            if kind == "text":
                m, p, pd = obj  # type: ignore[misc]
                text = clean_text(pd.get("text", ""))
                if not text:
                    continue
                if tool_lines:
                    lines.append("**Шаги ассистента:**")
                    lines.append("")
                    for n, what, note in tool_lines:
                        lines.append(f"{n}. {what}{note}")
                    lines.append("")
                    tool_lines = []
                ts = human(m["time_created"])
                lines.append(f"**Ассистент — {ts}:**")
                lines.append("")
                lines.append(text)
                lines.append("")
                emitted_text = True
            elif kind == "tool":
                m, p, pd = obj  # type: ignore[misc]
                tv = tool_view(p)
                what, note = describe_tool(tv)
                step_total += 1
                tool_lines.append((step_total, what, note))
            elif kind == "meta":
                m, mtype, mdata = obj  # type: ignore[misc]
                if mtype == "system":
                    ts = human(mdata.get("time", {}).get("created") or m["time_created"])
                    desc = clean_text(str(mdata.get("text", "")), 160)
                    lines.append(f"*[служебное уведомление {ts}: {desc}]*")
                    lines.append("")
        if tool_lines:
            lines.append("**Шаги ассистента:**")
            lines.append("")
            for n, what, note in tool_lines:
                lines.append(f"{n}. {what}{note}")
            lines.append("")
        if not emitted_text and not tool_lines and not any(k in {"meta", "synthetic"} for k, _ in blocks):
            pass

    for m in messages:
        mdata = json.loads(m["data"])
        if m["type"] == "user":
            if turn_no > 0:
                flush_block()
                pending = []
            turn_no += 1
            ts = human(mdata.get("time", {}).get("created") or m["time_created"])
            lines.append(f"## {turn_no}. Пользователь — {ts}")
            lines.append("")
            quoted = clean_text(mdata.get("text", "")).splitlines() or [""]
            lines.extend(f"> {ln}" if ln else ">" for ln in quoted)
            lines.append("")
            pending = []
        else:
            pending.append(m)
    flush_block()

    lines.append("---")
    lines.append("")
    lines.append(f"*Конец диалога. Выгружено {iso(sess['time_updated'])}; "
                 f"всего шагов инструментов: {step_total}.*")
    lines.append("")

    (out_dir / "dialog.md").write_text("\n".join(lines), encoding="utf-8")

    return {
        "order": order,
        "slug": folder_name,
        "session_id": sid,
        "title": sess["title"],
        "directory": sess["directory"],
        "model": model_label,
        "started": iso(sess["time_created"]),
        "updated": iso(sess["time_updated"]),
        "dialog_file": f"{folder_name}/dialog.md",
        "actions_file": f"{folder_name}/actions.jsonl",
        "stats": stats,
    }


# ------------------------------------------------------------------------- main
def main() -> int:
    parser = argparse.ArgumentParser(description="Экспорт истории диалогов OpenCode в файлы")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="путь к opencode.db")
    parser.add_argument("--workspace", type=Path, default=ROOT, help="рабочая папка, чьи диалоги выгружать")
    parser.add_argument("--out", type=Path, default=ROOT / "history", help="каталог выгрузки")
    parser.add_argument("--include-empty", action="store_true", help="включать сессии без сообщений")
    args = parser.parse_args()

    if not args.db.is_file():
        print(f"База OpenCode не найдена: {args.db}", file=sys.stderr)
        return 2

    out_root: Path = args.out
    out_root.mkdir(parents=True, exist_ok=True)

    tmp_dir = Path(tempfile.mkdtemp(prefix="opencode_export_"))
    snapshot = tmp_dir / "opencode.db"
    try:
        backup_database(args.db, snapshot)
        con = sqlite3.connect(str(snapshot))
        con.row_factory = sqlite3.Row

        workspace = norm_dir(str(args.workspace))
        all_sessions = con.execute(
            "select id, project_id, parent_id, fork_session_id, directory, title, agent, model, "
            "time_created, time_updated, time_archived from session_v2 order by time_created"
        ).fetchall()

        mine: list[sqlite3.Row] = []
        others: list[dict] = []
        for s in all_sessions:
            if norm_dir(s["directory"] or "") == workspace:
                count = con.execute("select count(*) from session_message where session_id=?", (s["id"],)).fetchone()[0]
                if count == 0 and not args.include_empty:
                    others.append({
                        "session_id": s["id"], "title": s["title"], "directory": s["directory"],
                        "started": iso(s["time_created"]), "updated": iso(s["time_updated"]),
                        "messages": 0, "reason_not_included": "пустая сессия без сообщений",
                    })
                    continue
                mine.append(s)
            else:
                count = con.execute("select count(*) from session_message where session_id=?", (s["id"],)).fetchone()[0]
                others.append({
                    "session_id": s["id"], "title": s["title"], "directory": s["directory"],
                    "started": iso(s["time_created"]), "updated": iso(s["time_updated"]),
                    "messages": count, "reason_not_included": "другой проект / другая рабочая папка",
                })

        meta = {
            "exported_at": iso(dt.datetime.now().timestamp() * 1000),
            "source_database": str(args.db),
            "snapshot_method": "sqlite3 backup API (read-only, консистентный снимок живой БД)",
            "workspace": str(args.workspace),
            "dialog_count": len(mine),
            "dialog_order": [],
            "other_sessions": others,
            "unavailable": UNAVAILABLE,
            "limits": [
                "В выгрузку попадает только то, что OpenCode хранит в своей SQLite-базе.",
                "Содержимое инструментов сохранено в том виде, в каком его вернул инструмент; "
                "очень большие выводы могли быть усечены харнессом.",
            ],
        }

        for order, s in enumerate(mine, start=1):
            info = export_session(con, s, out_root, order, args.workspace)
            meta["dialog_order"].append(info)
            print(f"[{order:02d}] {info['slug']}: {info['stats']}")

        (out_root / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Готово: {out_root} (диалогов: {len(mine)}, прочих сессий в meta: {len(others)})")
        con.close()
        return 0
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
