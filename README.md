# Star Wars Characters Async Loader

Проект для асинхронной загрузки персонажей Star Wars из API в базу данных.

## Структура проекта

- `migrate.py` - скрипт миграции базы данных
- `main.py` - скрипт загрузки данных из API
- `api_client.py` - клиент для работы с SWAPI
- `repository.py` - работа с базой данных
- `models.py` - модели данных
- `config.py` - настройки

## Установка и запуск

1. Установи зависимости:
```bash
pip install -r requirements.txt