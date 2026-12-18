# wishlist_project

Список желаний на Django (проект для студентов Цифровой кафедры, 2024–2025): регистрация и вход, добавление, редактирование и удаление своих желаний.

**Стек:** Python 3, Django 5.2, SQLite.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export DJANGO_DEBUG=1  # PowerShell: $env:DJANGO_DEBUG="1"
python manage.py test
python manage.py migrate
python manage.py runserver
```

Приложение откроется на http://127.0.0.1:8000/.

## Настройки через переменные окружения

| Переменная | По умолчанию | Описание |
|---|---|---|
| `DJANGO_SECRET_KEY` | нет | Вне режима разработки обязателен уникальный секрет из хранилища секретов |
| `DJANGO_DEBUG` | `0` | `1` только локально с тестовыми данными |
| `DJANGO_ALLOWED_HOSTS` | localhost,127.0.0.1,[::1] | Имена хостов через запятую |

Вне режима разработки нужен HTTPS для сессионных и CSRF cookie. Перед публикацией выполните `python manage.py check --deploy` и настройте HTTPS на сервере. Изменение и удаление требуют POST и CSRF-токен. Чужое и отсутствующее желание возвращают 404.

## Лицензия

[MIT](LICENSE)
