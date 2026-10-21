# Дос-Мукасан

Сайт истории ансамбля, состава, музыки, фотогалереи и электронного архива. Django 6, Python 3.12 или новее, SQLite. Интерфейс и материалы доступны на русском, казахском и английском языках.

## Локальный запуск

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Для создания администратора: `python manage.py createsuperuser`. Для проверки: `python manage.py test core`.

## Сервер

Задайте переменные окружения из `.env.example` в настройках хостинга. Файл `.env` автоматически не загружается. Используйте отдельный случайный `DJANGO_SECRET_KEY` и домены своего сайта в `ALLOWED_HOSTS`.

`Procfile` выполняет сборку статики, миграции и запускает Gunicorn. WSGI и ASGI по умолчанию используют `dos_mukasan.settings_prod`. Для рабочего сайта требуются HTTPS и раздача каталога `media` веб-сервером или хостингом. Статические файлы обслуживает WhiteNoise.

База `db.sqlite3` и каталог `media` должны храниться на постоянном диске и включаться в резервное копирование.

## Обновление материалов

- Источники исторических глав: `python manage.py import_history_sources`.
- Переводы состава: `python manage.py complete_member_translations`.
- Компиляция переводов интерфейса: `python create_locale.py`.
- Описание локализации: [docs/localization.md](docs/localization.md).
- Источники материалов: [docs/sources.md](docs/sources.md).
- Синтаксис текстов в админке: [ТЕГИ_ФОРМАТИРОВАНИЯ.txt](ТЕГИ_ФОРМАТИРОВАНИЯ.txt).

Команды импорта сохраняют существующие тексты и заполненные переводы.
