@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

echo ========================================
echo Запуск сервера Управление ДДС
echo ========================================
echo.

REM Проверка наличия виртуального окружения
if not exist "venv\Scripts\activate.bat" (
    echo Виртуальное окружение не найдено!
    echo Пожалуйста, сначала запустите setup.bat
    pause
    exit /b 1
)

REM Активация виртуального окружения
call venv\Scripts\activate.bat

REM Запуск сервера
echo Запуск сервера разработки...
echo Сервер будет доступен по адресу: http://127.0.0.1:8000/
echo.
echo Нажмите Ctrl+C для остановки сервера
echo.
python manage.py runserver

pause

