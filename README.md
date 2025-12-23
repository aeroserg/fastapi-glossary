# FastAPI Glossary

REST API для глоссария терминов на FastAPI с валидацией данных через Pydantic. Из дополнительных возможностей реализован только Docker.

## Состав
- FastAPI для CRUD.
- Pydantic-схемы для всех операций.
- Простое хранилище в памяти (данные сбрасываются при перезапуске).
- Dockerfile для упаковки приложения.

## Локальный запуск
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# вариант по умолчанию
uvicorn app.main:app --reload

# или без uvicorn CLI, с выбором порта/хоста
python -m app.main --host 0.0.0.0 --port 8010 --reload
# ENV переменные тоже работают: HOST=0.0.0.0 PORT=8010 python -m app.main
```
Сервис будет доступен на `http://127.0.0.1:8000` (или на указанном вами порте). Автодокументация по умолчанию доступна по `/docs` и `/redoc`.

## Запуск в Docker
```bash
docker build -t fastapi-glossary .
docker run -d -p 8000:8000 --name glossary fastapi-glossary
```
Публичный сервер не запущен: сетевой доступ в окружении ограничен, собранный образ готов к публикации на любом доступном хосте.

## Эндпоинты
- `GET /terms` — список терминов.
- `GET /terms/{keyword}` — поиск по ключевому слову.
- `POST /terms` — добавить термин `{keyword, description}`.
- `PUT /terms/{keyword}` — обновить ключ и/или описание.
- `DELETE /terms/{keyword}` — удалить термин.

## Проверка
- Добавление: `curl -X POST http://127.0.0.1:8000/terms -H 'Content-Type: application/json' -d '{"keyword":"fastapi","description":"ASGI web framework"}'`
- Список: `curl http://127.0.0.1:8000/terms`
- Удаление: `curl -X DELETE http://127.0.0.1:8000/terms/fastapi -i`
