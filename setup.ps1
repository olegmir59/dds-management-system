# -*- coding: utf-8 -*-
# PowerShell скрипт установки проекта
# Лучше работает с Unicode путями, чем CMD

Write-Host "========================================"
Write-Host "Установка проекта Управление ДДС"
Write-Host "========================================"
Write-Host ""

# Установка кодировки
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# Проверка версии Python
Write-Host "[0/6] Проверка Python..."
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ОШИБКА: Python не найден!" -ForegroundColor Red
    Write-Host "Установите Python 3.8 или выше с https://python.org" -ForegroundColor Yellow
    Write-Host ""
    pause
    exit 1
}
Write-Host "Найден: $pythonVersion" -ForegroundColor Green
Write-Host ""

# Создание виртуального окружения
Write-Host "[1/6] Создание виртуального окружения..."
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "ОШИБКА: Не удалось создать виртуальное окружение!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Возможные причины:" -ForegroundColor Yellow
    Write-Host "  1. В пути к проекту есть кириллица" -ForegroundColor Yellow
    Write-Host "  2. Недостаточно прав" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Решение: см. файл INSTALL_FIX.md" -ForegroundColor Cyan
    Write-Host ""
    pause
    exit 1
}
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

# Активация виртуального окружения
Write-Host "[2/6] Активация виртуального окружения..."
& .\venv\Scripts\Activate.ps1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ПРЕДУПРЕЖДЕНИЕ: Не удалось активировать окружение через Activate.ps1" -ForegroundColor Yellow
    Write-Host "Попытка изменить политику выполнения..." -ForegroundColor Yellow
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
    & .\venv\Scripts\Activate.ps1
}
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

# Обновление pip
Write-Host "[2.5/6] Обновление pip..."
python -m pip install --upgrade pip --quiet
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

# Установка зависимостей
Write-Host "[3/6] Установка зависимостей..."
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "ОШИБКА: Не удалось установить зависимости!" -ForegroundColor Red
    pause
    exit 1
}
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

# Создание миграций
Write-Host "[4/6] Создание миграций..."
python manage.py makemigrations
if ($LASTEXITCODE -ne 0) {
    Write-Host "ОШИБКА: Не удалось создать миграции!" -ForegroundColor Red
    pause
    exit 1
}
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

# Применение миграций
Write-Host "[5/6] Применение миграций..."
python manage.py migrate
if ($LASTEXITCODE -ne 0) {
    Write-Host "ОШИБКА: Не удалось применить миграции!" -ForegroundColor Red
    pause
    exit 1
}
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

# Загрузка тестовых данных
Write-Host "[6/6] Загрузка тестовых данных..."
python manage.py loaddata initial_data.json
if ($LASTEXITCODE -ne 0) {
    Write-Host "ПРЕДУПРЕЖДЕНИЕ: Не удалось загрузить тестовые данные." -ForegroundColor Yellow
    Write-Host "Это не критично, можно продолжить." -ForegroundColor Yellow
}
Write-Host "Готово!" -ForegroundColor Green
Write-Host ""

Write-Host "========================================"
Write-Host "Установка завершена успешно!" -ForegroundColor Green
Write-Host "========================================"
Write-Host ""
Write-Host "Для запуска сервера выполните:" -ForegroundColor Cyan
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "  python manage.py runserver" -ForegroundColor White
Write-Host ""
Write-Host "Или используйте файл run.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "Проверка кодировки:" -ForegroundColor Cyan
Write-Host "  python test_encoding.py" -ForegroundColor White
Write-Host ""
pause

