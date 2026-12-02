#!/usr/bin/env bash
# Устанавливаем зависимости
pip install -r requirements.txt

# Собираем статические файлы (CSS, картинки)
python manage.py collectstatic --no-input

# Применяем миграции к базе данных
python manage.py migrate