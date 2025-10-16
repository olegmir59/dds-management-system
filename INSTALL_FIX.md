# Решение проблем с установкой на Windows

## Проблема: кириллица в пути к проекту

### Симптомы
При запуске `setup.bat` появляется ошибка:
```
Fatal error in launcher: Unable to create process using '"C:\Users\...\venv\Scripts\python.exe"'
?? ??????? ????? ????????? ????.
```

### Причина
Python и виртуальное окружение на Windows плохо работают с путями, содержащими кириллицу или специальные символы.

---

## ✅ Решение 1: Переместить проект (РЕКОМЕНДУЕТСЯ)

### Шаг 1: Переименуйте папку проекта
Используйте **только латинские буквы, цифры, дефисы и подчеркивания**:

**НЕПРАВИЛЬНО:**
- `dds-test папка`
- `ддс-тест`
- `dds test` (пробел - тоже проблема)

**ПРАВИЛЬНО:**
- `dds-test`
- `dds_test`
- `dds-project`
- `cash_flow_app`

### Шаг 2: Переместите проект
```cmd
cd C:\Users\olegm\Desktop
move "dds-test папка" dds-test
cd dds-test
```

Или через Проводник Windows:
1. Откройте папку `C:\Users\olegm\Desktop`
2. Правый клик на папку проекта → Переименовать
3. Введите новое имя БЕЗ кириллицы: `dds-test`

### Шаг 3: Запустите установку заново
```cmd
cd C:\Users\olegm\Desktop\dds-test
setup.bat
```

---

## ✅ Решение 2: Установка вручную с правильной кодировкой

Если переименование не помогло или невозможно:

### Шаг 1: Откройте PowerShell (не CMD!)
PowerShell лучше работает с Unicode путями.

### Шаг 2: Выполните команды по очереди
```powershell
# Перейдите в папку проекта
cd "C:\Users\olegm\Desktop\dds-test папка"

# Установите кодировку
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# Создайте виртуальное окружение
python -m venv venv

# Активируйте его
.\venv\Scripts\Activate.ps1

# Если появится ошибка про политику выполнения, выполните:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Обновите pip
python -m pip install --upgrade pip

# Установите зависимости
pip install -r requirements.txt

# Создайте миграции
python manage.py makemigrations
python manage.py migrate

# Загрузите тестовые данные
python manage.py loaddata initial_data.json
```

### Шаг 3: Запуск сервера
```powershell
# В той же PowerShell
python manage.py runserver
```

---

## ✅ Решение 3: Создать проект в правильном месте заново

### Шаг 1: Выберите место БЕЗ кириллицы
```cmd
# Создайте папку проектов
mkdir C:\projects
cd C:\projects
```

### Шаг 2: Скопируйте файлы проекта
Скопируйте все файлы из старой папки в `C:\projects\dds-test`

### Шаг 3: Запустите установку
```cmd
cd C:\projects\dds-test
setup.bat
```

---

## 🔍 Проверка: правильный ли путь?

### Хороший путь (только латиница):
- `C:\projects\dds-test`
- `C:\dev\cash_flow`
- `D:\work\django-app`

### Плохой путь (с кириллицей или пробелами):
- `C:\Проекты\dds-test` ❌
- `C:\Users\Имя\Desktop\...` ❌
- `C:\My Projects\app` ❌ (пробел)
- `C:\dds-test папка` ❌

---

## 🚀 После успешной установки

Для запуска сервера в будущем:

### Если используете CMD:
```cmd
cd C:\projects\dds-test
run.bat
```

### Если используете PowerShell:
```powershell
cd C:\projects\dds-test
.\venv\Scripts\Activate.ps1
python manage.py runserver
```

---

## ⚠️ Дополнительные советы

### 1. Всегда используйте английские имена
Для любых проектов на Python/Django используйте только:
- Латинские буквы (a-z, A-Z)
- Цифры (0-9)
- Дефис (-) или подчеркивание (_)

### 2. Избегайте пробелов в путях
Вместо `My Project` используйте `my-project` или `my_project`

### 3. Короткие пути лучше
Вместо `C:\Users\Username\Desktop\Projects\Python\Django\...`
используйте `C:\projects\...`

### 4. Используйте PowerShell вместо CMD
PowerShell имеет лучшую поддержку Unicode и современных команд

### 5. Создайте папку для всех проектов
```cmd
mkdir C:\projects
# или
mkdir D:\dev
```

И храните все проекты там.

---

## 📞 Если ничего не помогло

1. **Проверьте версию Python:**
   ```cmd
   python --version
   ```
   Должна быть 3.8 или выше

2. **Переустановите Python:**
   - Скачайте с [python.org](https://www.python.org/downloads/)
   - При установке отметьте "Add Python to PATH"

3. **Попробуйте через Anaconda:**
   Anaconda лучше работает с путями на Windows
   ```cmd
   conda create -n dds python=3.11
   conda activate dds
   pip install -r requirements.txt
   ```

---

## ✅ Быстрая проверка

После установки запустите:
```cmd
python test_encoding.py
```

Если видите кириллицу без "кракозябр" - всё работает правильно!

