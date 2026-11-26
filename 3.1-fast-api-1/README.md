# Домашнее задание 3.1 — FastAPI (часть 1)

Сервис объявлений купли/продажи.

## Эндпоинты

| Метод | Путь |
|-------|------|
| POST | `/advertisement` |
| PATCH | `/advertisement/{advertisement_id}` |
| DELETE | `/advertisement/{advertisement_id}` |
| GET | `/advertisement/{advertisement_id}` |
| GET | `/advertisement?title=...&author=...` |

Поиск поддерживает query-параметры: `title`, `description`, `author`, `min_price`, `max_price` (подстрока для текстовых полей).

## Локальный запуск

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Документация: http://127.0.0.1:8000/docs

## Docker

```bash
docker build -t fastapi-ads .
docker run --rm -p 8000:8000 fastapi-ads
```