"""Инструменты (tools), доступные локальному LLM-агенту.

Здесь описаны схемы инструментов (в формате, который ожидает Ollama)
и их реализация на Python. Модуль ничего не знает про модель и диалог.
"""

import json
import locale
import subprocess
import sys

# Сколько символов вывода команды максимум отдаём модели.
MAX_OUTPUT_CHARS = 4000

# Таймаут выполнения одной команды, секунды.
COMMAND_TIMEOUT = 60

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "execute_command",
            "description": (
                "Выполняет команду в командной оболочке пользователя "
                "и возвращает код возврата, stdout и stderr."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": (
                            "Команда для выполнения, например 'dir' "
                            "или 'python --version'"
                        ),
                    }
                },
                "required": ["command"],
            },
        },
    }
]

# Псевдоним на случай, если код обращается к списку по старому имени.
tools = TOOLS


def _oem_encoding() -> str:
    """Кодировка консоли Windows (cp866 для русской локали).

    Важно: локаль Python (cp1251) не подходит — консольные утилиты пишут
    в OEM-кодировке, и cp1251 декодирует такие байты без ошибки,
    но в кракозябры.
    """
    if sys.platform != "win32":
        return "utf-8"
    try:
        import ctypes

        return f"cp{ctypes.windll.kernel32.GetOEMCP()}"
    except Exception:  # noqa: BLE001 - косметический fallback
        return "cp866"


def _decode_output(data: bytes) -> str:
    """Декодирует вывод команды: UTF-8, затем OEM-кодировка консоли, затем локаль."""
    encodings = (
        "utf-8",
        _oem_encoding(),
        locale.getpreferredencoding(False),
        "cp866",
    )
    for encoding in dict.fromkeys(encodings):  # без повторов, сохраняя порядок
        try:
            return data.decode(encoding)
        except (LookupError, UnicodeDecodeError):
            continue
    return data.decode("utf-8", errors="replace")


def _truncate(text: str, limit: int = MAX_OUTPUT_CHARS) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n... (вывод обрезан, всего {len(text)} символов)"


def run_command(command: str) -> str:
    """Выполняет команду в системной оболочке и возвращает читаемый результат."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            timeout=COMMAND_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return f"Ошибка: команда не завершилась за {COMMAND_TIMEOUT} секунд."
    except Exception as exc:  # noqa: BLE001 - результат уходит модели, а не пользователю
        return f"Ошибка при выполнении: {exc}"

    parts = [f"Код возврата: {result.returncode}"]
    stdout = _decode_output(result.stdout).strip()
    stderr = _decode_output(result.stderr).strip()
    if stdout:
        parts.append(f"stdout:\n{stdout}")
    if stderr:
        parts.append(f"stderr:\n{stderr}")
    if not stdout and not stderr:
        parts.append("(пустой вывод)")
    return _truncate("\n".join(parts))


# Связь имён инструментов и функций Python.
TOOL_FUNCTIONS = {
    "execute_command": run_command,
}

# Псевдоним на случай, если код обращается к словарю по старому имени.
available_tools = TOOL_FUNCTIONS


def _parse_arguments(arguments) -> dict:
    """Модели иногда присылают аргументы строкой JSON вместо словаря."""
    if arguments is None:
        return {}
    if isinstance(arguments, str):
        try:
            parsed = json.loads(arguments)
        except json.JSONDecodeError:
            return {}
        return parsed if isinstance(parsed, dict) else {}
    if isinstance(arguments, dict):
        return arguments
    return dict(arguments)


def run_tool(name: str, arguments) -> str:
    """Вызывает инструмент по имени, никогда не бросая исключение наружу."""
    function = TOOL_FUNCTIONS.get(name)
    if function is None:
        return f"Ошибка: инструмент '{name}' не найден. Доступны: {', '.join(TOOL_FUNCTIONS)}."

    try:
        return str(function(**_parse_arguments(arguments)))
    except TypeError as exc:
        return f"Ошибка: неверные аргументы для инструмента '{name}': {exc}"
    except Exception as exc:  # noqa: BLE001
        return f"Ошибка при выполнении инструмента '{name}': {exc}"
