# Ответ на обращение 4: выгрузка истории, ключи и недоступные сервисы

## История работы с AI

Выгружена из локальной базы OpenCode в папку `history/`:

- `history/README.md` — описание выгрузки, порядок диалогов, недоступные части;
- `history/meta.json` — паспорт: время снимка, статистика, список прочих сессий;
- `history/01-a-i-character/dialog.md` — читаемая стенограмма диалога;
- `history/01-a-i-character/actions.jsonl` — полный машинный журнал (тексты,
  reasoning, вызовы инструментов с параметрами и выводом);
- `history/01-a-i-character/final-answer-04.md` — этот ответ (записан вручную).

Скрипт для повторной выгрузки: `scripts/export_history.py` (SQLite backup API,
только чтение, база OpenCode не изменяется).

### Диалоги и порядок

В проекте `AICharacter` один диалог:

| Порядок | Диалог | Сессия | Период | Реплики пользователя |
|---|---|---|---|---|
| 01 | «Переход в папку AICharacter» | `ses_d8a7aab77ffeapC25fwvZ4pj1B` | 2026-12-14 20:06 — 2026-12-15 18:44 | 1) переход в папку; 2) создание проекта «Живой собеседник»; 3) адаптация без переобучения LLM; 4) выгрузка истории и ключи |

Остальные 10 сессий в базе OpenCode относятся к другим проектам (`TestOtherPlugins`,
`WheelOfFortune`, `AbletonAI`, `TestLocalLLMAIAgents`), в выгрузку не включены и
перечислены в `history/meta.json` → `other_sessions`. На момент снимка в диалоге 01:
118 сообщений, 4 реплики пользователя, 6 текстовых ответов, 163 вызова инструментов,
89 reasoning-частей, 5 synthetic-событий; всего 274 записи в `actions.jsonl`.

### Что в истории недоступно

- Системные промпты и окружение, отправлявшиеся модели, в базе OpenCode не хранятся
  как сообщения (есть только служебные уведомления о смене инструкций/папки).
- Reasoning-трейсы модели сохранены только в `actions.jsonl` (`kind=reasoning`) и не
  выводятся в `dialog.md`.
- События после момента снимка (включая этот финальный ответ и шаги после снимка) в
  автоматическую выгрузку не попали; ответ сохранён вручную в `final-answer-04.md`.
- Логи фоновых shell-заданий лежат вне БД (`~/.local/share/opencode/shell`) и не
  выгружены; в `actions.jsonl` есть только вернувшиеся в сессию результаты вызовов.
- Панель/книга OpenCode как отдельный артефакт недоступна — источник только SQLite-база.
- Очень большие выводы инструментов могли быть усечены харнессом.

## Ключ для запуска

Для запуска ключ **не нужен**: проект работает офлайн, в `.env` стоит
`LLM_PROVIDER=mock`. Сейчас `.env` существует, `LLM_API_KEY` в нём пуст, переменная
`LLM_API_KEY` в окружении не задана. Реальные запросы не выполнялись и не проверялись.

Как получить ключ и куда добавить (подробно — `docs/LLM_SETUP.md`):

1. **OpenAI:** зарегистрироваться на <https://platform.openai.com>, открыть
   <https://platform.openai.com/api-keys> → Create new secret key → скопировать
   `sk-...`. Вписать в `C:\Users\max0s\OpenIDEProjects\AICharacter\.env`:

   ```dotenv
   LLM_PROVIDER=openai
   LLM_BASE_URL=https://api.openai.com/v1
   LLM_API_KEY=sk-...
   LLM_MODEL=gpt-4o-mini
   ```

2. **OpenRouter:** создать ключ на <https://openrouter.ai/keys> (`sk-or-...`), вписать:

   ```dotenv
   LLM_PROVIDER=openrouter
   LLM_BASE_URL=https://openrouter.ai/api/v1
   LLM_API_KEY=sk-or-...
   LLM_MODEL=openai/gpt-4o-mini
   ```

`.env` создан из `.env.example`, в `.gitignore`, читается при старте; переменные
окружения процесса имеют приоритет над `.env`. После правки перезапустите сервер:
`.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload`. В логе должно быть
`LLM: openai (...)`; при пустом ключе для `openai`/`openrouter` проект предупредит и
откатится на `mock`.

## Недоступные сервисы и как включить реальные запросы

Проверено 2026-12-15: OpenAI/OpenRouter — без ключа; `ollama` не установлен,
`http://127.0.0.1:11434/api/tags` не отвечает; LM Studio на
`http://127.0.0.1:1234/v1/models` не отвечает.

| Сервис | Состояние | `LLM_PROVIDER` | `LLM_BASE_URL` | `LLM_API_KEY` | `LLM_MODEL` |
|---|---|---|---|---|---|
| OpenAI API | нет ключа | `openai` | `https://api.openai.com/v1` | `sk-...` | `gpt-4o-mini` |
| OpenRouter | нет ключа | `openrouter` | `https://openrouter.ai/api/v1` | `sk-or-...` | `openai/gpt-4o-mini` |
| Ollama | не установлен | `ollama` | `http://127.0.0.1:11434/v1` | `ollama` | `llama3.1` |
| LM Studio | сервер не запущен | `lmstudio` | `http://127.0.0.1:1234/v1` | `lm-studio` | id из `/v1/models` |

Как включить:

- **OpenAI / OpenRouter:** получить ключ по ссылкам выше, прописать параметры в `.env`,
  перезапустить сервер.
- **Ollama:** установить с <https://ollama.com/download/windows>, выполнить
  `ollama serve` и `ollama pull llama3.1` (или другую модель), прописать параметры
  из таблицы в `.env`, перезапустить сервер.
- **LM Studio:** установить с <https://lmstudio.ai>, скачать модель, запустить
  локальный сервер (порт 1234), взять id модели из `/v1/models`, прописать параметры
  в `.env`, перезапустить сервер.

Пока сервис недоступен или ключ не добавлен, оставляйте `LLM_PROVIDER=mock` —
приложение, тесты и адаптация работают полностью офлайн. Полная инструкция и
пояснения по проверке — в `docs/LLM_SETUP.md` и `history/README.md`.
