# Домашнее задание 2.3 — Aiohttp

REST API объявлений (перенос сервиса с Flask).

## Поля объявления

- `title` — заголовок
- `description` — описание
- `owner` — владелец
- `created_at` — дата создания (UTC, ISO 8601)
- `id` — идентификатор

## Маршруты

| Метод | Путь | Описание |
|-------|------|----------|
| POST | `/ads` | Создать объявление |
| GET | `/ads` | Список объявлений |
| GET | `/ads?id={id}` | Получить по id (как во Flask) |
| GET | `/ads/{ad_id}` | Получить по id |
| PUT | `/ads/{ad_id}` | Редактировать |
| DELETE | `/ads/{ad_id}` | Удалить |

## Запуск

```bash
pip install -r requirements.txt
python app.py
```

Сервис слушает `http://0.0.0.0:8080`.

## Docker (задание 2*)

```bash
docker build -t aiohttp-ads .
docker run --rm -p 8080:8080 aiohttp-ads
```

Проверка:

```bash
curl -X POST http://localhost:8080/ads \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Test\",\"description\":\"Desc\",\"owner\":\"user@example.com\"}"
```