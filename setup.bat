@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

echo ========================================
echo Установка проекта Управление ДДС
echo ========================================
echo.

REM Создание виртуального окружения
echo [1/6] Создание виртуального окружения...
python -m venv venv
if %ERRORLEVEL% NEQ 0 (
    echo Ошибка при создании виртуального окружения!
    pause
    exit /b 1
)
echo Готово!
echo.

REM Активация виртуального окружения
echo [2/6] Активация виртуального окружения...
call venv\Scripts\activate.bat
echo Готово!
echo.

REM Установка зависимостей
echo [3/6] Установка зависимостей...
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Ошибка при установке зависимостей!
    pause
    exit /b 1
)
echo Готово!
echo.

REM Создание миграций
echo [4/6] Создание миграций...
python manage.py makemigrations
if %ERRORLEVEL% NEQ 0 (
    echo Ошибка при создании миграций!
    pause
    exit /b 1
)
echo Готово!
echo.

REM Применение миграций
echo [5/6] Применение миграций...
python manage.py migrate
if %ERRORLEVEL% NEQ 0 (
    echo Ошибка при применении миграций!
    pause
    exit /b 1
)
echo Готово!
echo.

REM Загрузка тестовых данных
echo [6/6] Загрузка тестовых данных...
python manage.py loaddata initial_data.json
if %ERRORLEVEL% NEQ 0 (
    echo Предупреждение: Не удалось загрузить тестовые данные.
)
echo Готово!
echo.

echo ========================================
echo Установка завершена успешно!
echo ========================================
echo.
echo Для запуска сервера выполните:
echo   venv\Scripts\activate.bat
echo   python manage.py runserver
echo.
echo Или используйте файл run.bat
echo.
pause

