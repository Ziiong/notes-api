
# Notes API

REST API для управления заметками на Python с использованием FastAPI и PostgreSQL.

## Технологии

- Python 3.12+
- FastAPI
- PostgreSQL
- asyncpg
- Pydantic
- uv
- Ruff
- mypy

## Возможности

- Создание заметок
- Получение списка заметок
- Удаление заметок
- Валидация входных данных
- Авторизация по Bearer-токену
- Автоматическое создание таблицы при запуске

## Установка и запуск

### 1. Клонирование репозитория

~~~powershell
git clone https://github.com/USERNAME/notes-api.git
cd notes-api
~~~

Замените `USERNAME` на имя владельца репозитория.

### 2. Установка зависимостей

Установите Python 3.12+, uv и PostgreSQL.

Выполните:

~~~powershell
uv sync
~~~

### 3. Настройка PostgreSQL

Создайте базу данных:

~~~sql
CREATE DATABASE notes_db;
~~~

Таблица `notes` будет создана автоматически при запуске приложения.

### 4. Переменные окружения

Создайте файл `.env` на основе `.env.example`.

Укажите параметры подключения к PostgreSQL и собственный секретный `API_TOKEN`.

Настоящие пароли и токены не должны попадать в Git.

### 5. Запуск приложения

~~~powershell
uv run --env-file .env fastapi dev app.py
~~~

После запуска сервер доступен по адресу:

http://127.0.0.1:8000

Интерактивная документация:

http://127.0.0.1:8000/docs

## API-эндпоинты

| Метод | Путь | Описание |
|---|---|---|
| POST | /notes | Создать заметку |
| GET | /notes | Получить все заметки |
| DELETE | /notes/{note_id} | Удалить заметку |

### Пример создания заметки

POST /notes

~~~json
{
  "title": "Изучить FastAPI",
  "content": "Подключить PostgreSQL"
}
~~~

Успешный ответ: `201 Created`.

### Получение заметок

GET /notes

Возвращает JSON-массив заметок, отсортированных по ID.

Успешный ответ: `200 OK`.

### Удаление заметки

DELETE /notes/{note_id}

- `204 No Content` — заметка удалена
- `404 Not Found` — заметка не существует

## Авторизация

Для работы с API необходимо передать заголовок:

~~~http
Authorization: Bearer YOUR_API_TOKEN
~~~

Токен задаётся через переменную окружения `API_TOKEN`.

- `401 Unauthorized` — токен отсутствует
- `403 Forbidden` — токен неверный

Документация `/docs` и `/openapi.json` доступна без токена.

## Проверка качества кода

Проверка Ruff:

~~~powershell
uv run ruff check app.py auth.py database.py schemas.py
uv run ruff format --check app.py auth.py database.py schemas.py
~~~

Проверка mypy:

~~~powershell
uv run mypy app.py auth.py database.py schemas.py
~~~
