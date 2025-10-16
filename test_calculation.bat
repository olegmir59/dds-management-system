@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

echo ========================================
echo Тест правильности подсчета сумм
echo ========================================
echo.

REM Проверка наличия виртуального окружения
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo Виртуальное окружение не найдено.
    echo Запуск без активации виртуального окружения...
    echo.
)

python test_calculation.py

echo.
pause
