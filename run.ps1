# -*- coding: utf-8 -*-
# PowerShell скрипт запуска сервера

Write-Host "========================================"
Write-Host "Запуск сервера Управление ДДС"
Write-Host "========================================"
Write-Host ""

# Установка кодировки
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# Проверка наличия виртуального окружения
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "ОШИБКА: Виртуальное окружение не найдено!" -ForegroundColor Red
    Write-Host "Сначала запустите setup.ps1 или setup.bat" -ForegroundColor Yellow
    Write-Host ""
    pause
    exit 1
}

# Активация виртуального окружения
Write-Host "Активация виртуального окружения..."
& .\venv\Scripts\Activate.ps1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ПРЕДУПРЕЖДЕНИЕ: Не удалось активировать через Activate.ps1" -ForegroundColor Yellow
    Write-Host "Попытка изменить политику выполнения..." -ForegroundColor Yellow
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
    & .\venv\Scripts\Activate.ps1
}

# Запуск сервера
Write-Host ""
Write-Host "Запуск сервера разработки..." -ForegroundColor Green
Write-Host "Сервер будет доступен по адресу: http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host ""
Write-Host "Нажмите Ctrl+C для остановки сервера" -ForegroundColor Yellow
Write-Host ""

python manage.py runserver

Write-Host ""
pause

