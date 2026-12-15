"""Локальный LLM-агент на Ollama с доступом к командной строке.

Запуск:
    python llm.py

Агент отправляет запрос модели вместе со схемой инструмента
`execute_command`, выполняет запрошенные команды и возвращает
результат обратно модели, пока она не даст финальный ответ.
"""

import platform

import ollama

from llm_tools import TOOLS, run_tool

# Модель должна быть скачана заранее: `ollama list`.
MODEL = "qwen3.5-9b:latest"

# Предохранитель от бесконечной цепочки вызовов инструментов.
MAX_TOOL_ROUNDS = 5

SYSTEM_PROMPT = (
    "Ты — полезный ИИ-ассистент и агент разработчика.\n"
    f"Ты работаешь на {platform.system()} {platform.release()}, "
    "командная оболочка — системная (на Windows это cmd.exe, на Linux/macOS — sh).\n"
    "Для получения информации о системе, файлах и т.п. используй инструмент "
    "`execute_command` и только потом отвечай.\n"
    "Используй команды, подходящие для текущей ОС (на Windows — dir, type, where).\n"
    "Длинный вывод команд может быть обрезан. Отвечай кратко и по делу, "
    "на языке пользователя."
)

# История сообщений (контекст диалога).
messages = [{"role": "system", "content": SYSTEM_PROMPT}]


def _assistant_message(message) -> dict:
    """Приводит ответ модели к простому словарю для истории диалога."""
    result = {"role": "assistant", "content": message.get("content") or ""}
    tool_calls = message.get("tool_calls") or []
    if tool_calls:
        result["tool_calls"] = [
            {
                "function": {
                    "name": call["function"]["name"],
                    "arguments": call["function"]["arguments"],
                }
            }
            for call in tool_calls
        ]
    return result


def _finish(answer: str) -> str:
    messages.append({"role": "assistant", "content": answer})
    return answer


def ask(user_input: str) -> str:
    """Отправляет сообщение пользователя модели и обрабатывает вызовы инструментов."""
    messages.append({"role": "user", "content": user_input})

    for _ in range(MAX_TOOL_ROUNDS):
        response = ollama.chat(model=MODEL, messages=messages, tools=TOOLS)
        message = response["message"]
        tool_calls = message.get("tool_calls") or []

        messages.append(_assistant_message(message))

        if not tool_calls:
            answer = (message.get("content") or "").strip()
            answer = answer or "(модель вернула пустой ответ)"
            # Ответ уже добавлен в историю выше — обновляем текст, а не дублируем.
            messages[-1]["content"] = answer
            return answer

        for call in tool_calls:
            name = call["function"]["name"]
            arguments = call["function"]["arguments"]
            print(f" -> Вызов инструмента: {name} {arguments}")

            result = run_tool(name, arguments)
            preview = result if len(result) <= 300 else result[:300] + " ..."
            print(f"    Результат:\n{preview}\n")

            messages.append(
                {"role": "tool", "tool_name": name, "content": result}
            )

    return _finish(
        "Не удалось получить ответ: превышен лимит вызовов инструментов "
        f"({MAX_TOOL_ROUNDS})."
    )


def chat_loop() -> None:
    print("🤖 Агент запущен. Введите 'выход' для завершения.")
    print("Попробуйте спросить: 'Какая у меня версия Python?' или 'Покажи файлы в этой папке'.\n")

    while True:
        try:
            user_input = input("Вы: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nЗавершение работы.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("выход", "exit", "quit"):
            print("Завершение работы.")
            break

        try:
            answer = ask(user_input)
        except Exception as exc:  # noqa: BLE001 - не роняем диалог из-за сбоя модели
            print(f"\n[Ошибка при обращении к модели] {exc}\n")
            continue

        print(f"\nАгент: {answer}\n")


if __name__ == "__main__":
    chat_loop()
