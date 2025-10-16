#!/bin/bash

echo "========================================"
echo "Установка проекта Управление ДДС"
echo "========================================"
echo ""

# Создание виртуального окружения
echo "[1/6] Создание виртуального окружения..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "Ошибка при создании виртуального окружения!"
    exit 1
fi
echo "Готово!"
echo ""

# Активация виртуального окружения
echo "[2/6] Активация виртуального окружения..."
source venv/bin/activate
echo "Готово!"
echo ""

# Установка зависимостей
echo "[3/6] Установка зависимостей..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Ошибка при установке зависимостей!"
    exit 1
fi
echo "Готово!"
echo ""

# Создание миграций
echo "[4/6] Создание миграций..."
python manage.py makemigrations
if [ $? -ne 0 ]; then
    echo "Ошибка при создании миграций!"
    exit 1
fi
echo "Готово!"
echo ""

# Применение миграций
echo "[5/6] Применение миграций..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "Ошибка при применении миграций!"
    exit 1
fi
echo "Готово!"
echo ""

# Загрузка тестовых данных
echo "[6/6] Загрузка тестовых данных..."
python manage.py loaddata initial_data.json
if [ $? -ne 0 ]; then
    echo "Предупреждение: Не удалось загрузить тестовые данные."
fi
echo "Готово!"
echo ""

echo "========================================"
echo "Установка завершена успешно!"
echo "========================================"
echo ""
echo "Для запуска сервера выполните:"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "Или используйте файл run.sh"
echo ""

