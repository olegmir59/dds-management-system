# 🚑 БЫСТРОЕ РЕШЕНИЕ ВАШЕЙ ПРОБЛЕМЫ

## Проблема
При запуске `setup.bat` появляется ошибка:
```
Fatal error in launcher: Unable to create process using ...
?? ??????? ????? ????????? ????.
```

## Причина
**Кириллица в названии папки проекта!**

Ваш путь: `C:\Users\olegm\Desktop\dds-test папка\`  
Слово "папка" вызывает проблему.

---

## ✅ РЕШЕНИЕ (выберите один способ)

### Способ 1: Переименовать папку (САМЫЙ ПРОСТОЙ)

**Шаг 1:** Закройте все окна терминала/консоли

**Шаг 2:** Откройте Проводник Windows и перейдите в:
```
C:\Users\olegm\Desktop
```

**Шаг 3:** Найдите папку с проектом (например "dds-test папка")

**Шаг 4:** Правый клик → Переименовать → введите новое имя:
```
dds-test
```
(БЕЗ слова "папка", БЕЗ кириллицы, БЕЗ пробелов)

**Шаг 5:** Откройте новый CMD или PowerShell:
```cmd
cd C:\Users\olegm\Desktop\dds-test
setup.bat
```

**Готово!** ✅

---

### Способ 2: Использовать PowerShell

PowerShell лучше работает с кириллицей.

**Шаг 1:** Откройте PowerShell (не CMD!)
- Win+X → "Windows PowerShell" или "Терминал Windows"

**Шаг 2:** Перейдите в папку проекта:
```powershell
cd "C:\Users\olegm\Desktop\dds-test папка"
```

**Шаг 3:** Запустите PowerShell скрипт:
```powershell
.\setup.ps1
```

**Если появится ошибка про политику выполнения:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\setup.ps1
```

**Готово!** ✅

---

### Способ 3: Переместить в другое место

**Шаг 1:** Создайте новую папку БЕЗ кириллицы:
```cmd
mkdir C:\projects
```

**Шаг 2:** Скопируйте ВСЕ файлы проекта из старой папки в новую:
- Из: `C:\Users\olegm\Desktop\dds-test папка\`
- В: `C:\projects\dds-test\`

**Шаг 3:** Запустите установку:
```cmd
cd C:\projects\dds-test
setup.bat
```

**Готово!** ✅

---

## 🎯 Проверка после установки

После успешной установки проверьте кодировку:
```cmd
python test_encoding.py
```

Или:
```cmd
test_encoding.bat
```

Вы должны увидеть русский текст без "кракозябр".

---

## 🚀 Запуск сервера

После успешной установки запустите сервер:

**CMD:**
```cmd
run.bat
```

**PowerShell:**
```powershell
.\run.ps1
```

Откройте браузер: http://127.0.0.1:8000/

---

## ❓ Новая проблема: "Permission denied"

Если после переименования появилась ошибка:
```
Error: [Errno 13] Permission denied: ...venv\Scripts\python.exe
```

### Быстрое решение:

**Шаг 1:** Удалите старую папку venv:
```cmd
cd C:\Users\olegm\Desktop\dds-test
rmdir /s /q venv
```

**Шаг 2:** Запустите установку снова:
```cmd
setup.bat
```

**Если не помогло:**
1. Запустите `setup.bat` с правами администратора (правый клик → "Запуск от имени администратора")
2. Или временно отключите антивирус
3. Или переместите проект в `C:\projects\dds-test`

**Подробнее:** Откройте [PERMISSION_FIX.md](PERMISSION_FIX.md) для 8 способов решения

---

## ❓ Если ничего не помогло

1. **Проверьте версию Python:**
   ```cmd
   python --version
   ```
   Должна быть 3.8 или выше

2. **Откройте файлы помощи:**
   - **[PERMISSION_FIX.md](PERMISSION_FIX.md)** - проблемы с правами доступа
   - **[INSTALL_FIX.md](INSTALL_FIX.md)** - проблемы с установкой
   - **[ENCODING_FIX.md](ENCODING_FIX.md)** - проблемы с кириллицей

---

## 📞 Дополнительные ресурсы

- **[INSTALL_FIX.md](INSTALL_FIX.md)** - подробные инструкции по установке
- **[ENCODING_FIX.md](ENCODING_FIX.md)** - решение проблем с кириллицей
- **[README.md](README.md)** - основная документация

---

**Совет:** В будущем всегда используйте для проектов пути БЕЗ кириллицы:
- ✅ `C:\projects\my-app`
- ✅ `C:\dev\django_project`
- ❌ `C:\Проекты\приложение`
- ❌ `C:\My Projects\app папка`

