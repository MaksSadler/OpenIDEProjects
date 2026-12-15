# Подключение реальной LLM: ключи и параметры

Проект запускается и проходит тесты **без ключа и без сети**: по умолчанию в `.env`
стоит `LLM_PROVIDER=mock`, а `LLM_API_KEY` пуст. В этом режиме ответы генерирует
встроенная офлайн-модель `MockLLM` (`app/llm/mock.py`), поэтому реальные запросы
к внешним и локальным LLM в текущем окружении **не выполнялись и не проверялись**.

## Где лежит конфигурация

- Файл: `C:\Users\max0s\OpenIDEProjects\AICharacter\.env` (создан из `.env.example`,
  в `.gitignore`, в репозиторий не попадает).
- Шаблон: `.env.example`.
- Настройки читает `app/config.py` (`Settings.from_env`) один раз при старте сервера.
- Переменные окружения процесса имеют приоритет над `.env`: значение из `.env`
  подставляется, только если такая переменная ещё не задана в системе.
- После правки `.env` сервер нужно перезапустить.

## OpenAI (нужен ключ)

1. Зарегистрируйтесь/войдите на <https://platform.openai.com>.
2. Откройте <https://platform.openai.com/api-keys> → **Create new secret key**.
3. Скопируйте ключ вида `sk-...` (показывается один раз) и при необходимости
   пополните баланс/настройте биллинг в кабинете.
4. Впишите в `.env`:

```dotenv
LLM_PROVIDER=openai
LLM_BASE_URL=https://api.openai.com/v1
LLM_API_KEY=sk-...
LLM_MODEL=gpt-4o-mini
LLM_TEMPERATURE=0.85
LLM_MAX_TOKENS=300
```

## OpenRouter (нужен ключ)

1. Зарегистрируйтесь на <https://openrouter.ai> и создайте ключ на
   <https://openrouter.ai/keys> (вид `sk-or-...`).
2. Впишите в `.env`:

```dotenv
LLM_PROVIDER=openrouter
LLM_BASE_URL=https://openrouter.ai/api/v1
LLM_API_KEY=sk-or-...
LLM_MODEL=openai/gpt-4o-mini
```

Модель можно заменить на любую доступную в каталоге OpenRouter.

## Как включить и проверить реальные запросы

1. Сохраните `.env` в UTF-8 (без кавычек вокруг значений).
2. Перезапустите сервер из папки проекта:

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
   ```

3. Посмотрите лог запуска:
   - реальный режим: `LLM: openai (https://api.openai.com/v1, модель gpt-4o-mini)`
     (или `openrouter`/`ollama`/`lmstudio`);
   - если для `openai`/`openrouter` ключ пуст — предупреждение
     `LLM_PROVIDER=..., но LLM_API_KEY не задан — использую mock`;
   - неизвестный провайдер — `Неизвестный LLM_PROVIDER=... — использую mock`.
4. Отправьте сообщение в веб-интерфейсе или проверьте API:

   ```powershell
   $body = [Text.Encoding]::UTF8.GetBytes('{"text":"Привет! Как ты?"}')
   Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/message `
     -ContentType "application/json; charset=utf-8" -Body $body
   ```

   В поле `text` придёт ответ выбранной модели. Ошибки `401/403` означают неверный
   или неактивный ключ, ошибки соединения — недоступный `LLM_BASE_URL`.

Клиент `OpenAICompatLLM` (`app/llm/openai_compat.py`) шлёт `POST {LLM_BASE_URL}/chat/completions`
с заголовком `Authorization: Bearer <LLM_API_KEY>` (если ключ непустой), телом
`{"model", "messages", "temperature", "max_tokens"}` и таймаутом 60 с (1 повтор).
Ключ не пишется в логи и не сохраняется в `data/`.

## Недоступные сервисы в этом окружении

Проверка на 2026-12-15:

| Сервис | Проверка | Состояние | Параметры для включения |
|---|---|---|---|
| OpenAI API | `.env`: `LLM_API_KEY` пуст, `LLM_PROVIDER=mock` | недоступен без ключа | `LLM_PROVIDER=openai`, `LLM_BASE_URL=https://api.openai.com/v1`, `LLM_MODEL=gpt-4o-mini`, `LLM_API_KEY=sk-...` |
| OpenRouter | ключ не задан | недоступен без ключа | `LLM_PROVIDER=openrouter`, `LLM_BASE_URL=https://openrouter.ai/api/v1`, `LLM_MODEL=<модель каталога>`, `LLM_API_KEY=sk-or-...` |
| Ollama | `ollama` не установлен; `http://127.0.0.1:11434/api/tags` не отвечает | недоступен | установить Ollama, запустить сервер, скачать модель; `.env`: `LLM_PROVIDER=ollama`, `LLM_BASE_URL=http://127.0.0.1:11434/v1`, `LLM_API_KEY=ollama`, `LLM_MODEL=llama3.1` |
| LM Studio | `http://127.0.0.1:1234/v1/models` не отвечает | недоступен | установить LM Studio, загрузить модель и запустить локальный сервер; `.env`: `LLM_PROVIDER=lmstudio`, `LLM_BASE_URL=http://127.0.0.1:1234/v1`, `LLM_API_KEY=lm-studio`, `LLM_MODEL=<id модели из /v1/models>` |

### Как поднять локальные сервисы без ключа

**Ollama (Windows):**

1. Скачайте и установите Ollama: <https://ollama.com/download/windows>.
2. В терминале: `ollama serve` (обычно уже работает после установки), затем
   `ollama pull llama3.1` (или другую модель, например `qwen2.5:7b`).
3. Проверьте: `Invoke-WebRequest http://127.0.0.1:11434/v1/models`.
4. Пропишите в `.env` значения из таблицы выше и перезапустите приложение.
   `LLM_API_KEY` для Ollama может быть любым непустым (`ollama`) — клиент всё равно
   отправит его как Bearer-токен, локальный сервер его игнорирует.

**LM Studio:**

1. Установите LM Studio: <https://lmstudio.ai>, скачайте модель.
2. На вкладке Developer / Local Server запустите сервер (порт 1234 по умолчанию).
3. Проверьте `Invoke-WebRequest http://127.0.0.1:1234/v1/models` и возьмите `id`
   модели из ответа.
4. Пропишите в `.env` значения из таблицы и перезапустите приложение.

Пока сервис не поднят или ключ не вписан, оставляйте `LLM_PROVIDER=mock` — приложение,
тесты и адаптация работают полностью офлайн. Реальные запросы начнут уходить только
после перезапуска с корректным `LLM_PROVIDER` (и ключом для `openai`/`openrouter`).
