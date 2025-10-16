# Инструкции по загрузке проекта на GitHub

## Шаг 1: Создание репозитория на GitHub

1. Войдите на [GitHub](https://github.com)
2. Нажмите на кнопку "+" в правом верхнем углу
3. Выберите "New repository"
4. Заполните форму:
   - **Repository name:** `dds-management-system` (или любое другое имя)
   - **Description:** `Веб-сервис для управления движением денежных средств (ДДС) на Django`
   - **Visibility:** Public или Private (по вашему выбору)
   - ❌ НЕ устанавливайте галочки:
     - "Add a README file"
     - "Add .gitignore"
     - "Choose a license"
     (эти файлы уже созданы в проекте)
5. Нажмите "Create repository"

## Шаг 2: Инициализация Git в локальном проекте

Откройте терминал (PowerShell) в папке проекта:

```bash
cd "C:\Users\olegm\Desktop\dds-test папка"
```

Инициализируйте Git репозиторий:

```bash
git init
```

## Шаг 3: Добавление файлов в Git

Добавьте все файлы проекта:

```bash
git add .
```

Проверьте, что файлы добавлены:

```bash
git status
```

## Шаг 4: Создание первого коммита

```bash
git commit -m "Initial commit: Полная реализация системы управления ДДС"
```

## Шаг 5: Подключение к удаленному репозиторию

Замените `YOUR_USERNAME` и `YOUR_REPO_NAME` на ваши данные:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

Пример:
```bash
git remote add origin https://github.com/ivanov/dds-management-system.git
```

## Шаг 6: Переименование ветки в main (если нужно)

```bash
git branch -M main
```

## Шаг 7: Отправка кода на GitHub

```bash
git push -u origin main
```

При первой отправке GitHub может запросить аутентификацию:
- Введите ваш username
- Вместо пароля используйте [Personal Access Token](https://github.com/settings/tokens)

## Шаг 8: Проверка

1. Обновите страницу вашего репозитория на GitHub
2. Убедитесь, что все файлы загружены
3. Проверьте, что README.md отображается на главной странице

## Структура веток (рекомендуемая)

```bash
# Создайте ветку для разработки
git checkout -b develop

# Создайте ветки для функций (опционально)
git checkout -b feature/authentication
git checkout -b feature/export-data
```

## Настройка GitHub Pages (опционально)

Если хотите разместить документацию на GitHub Pages:

1. Перейдите в Settings → Pages
2. Source: выберите ветку `main` и папку `/docs`
3. Нажмите Save

## Добавление Topics на GitHub

Добавьте теги для лучшей видимости:

1. Перейдите на главную страницу репозитория
2. Нажмите на шестеренку рядом с "About"
3. Добавьте topics:
   - `django`
   - `python`
   - `bootstrap`
   - `finance-management`
   - `cash-flow`
   - `web-application`
   - `crud`
   - `sqlite`

## Создание Release (опционально)

1. Перейдите в Releases → Create a new release
2. Tag version: `v1.0.0`
3. Release title: `Первый релиз - Полнофункциональная система управления ДДС`
4. Описание: скопируйте из CHANGELOG.md
5. Прикрепите ZIP архив (опционально)
6. Нажмите "Publish release"

## Обновление кода (в будущем)

После внесения изменений:

```bash
git add .
git commit -m "Описание изменений"
git push origin main
```

## Создание README с badges (опционально)

Добавьте в начало README.md:

```markdown
# Управление ДДС

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/django-4.2.7-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Status](https://img.shields.io/badge/status-production--ready-brightgreen.svg)
```

## Useful Git Commands

```bash
# Проверка статуса
git status

# Просмотр истории
git log --oneline

# Просмотр изменений
git diff

# Отмена изменений
git checkout -- filename.py

# Создание .gitignore (если забыли)
echo "venv/" >> .gitignore
echo "db.sqlite3" >> .gitignore
echo "*.pyc" >> .gitignore

# Обновление с GitHub
git pull origin main

# Клонирование репозитория
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

## Решение частых проблем

### Проблема: "fatal: remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

### Проблема: Конфликт веток

```bash
git pull origin main --rebase
```

### Проблема: Забыли добавить .gitignore

```bash
# Удалить файлы из отслеживания (но не с диска)
git rm --cached db.sqlite3
git rm -r --cached venv/

# Добавить в .gitignore
echo "db.sqlite3" >> .gitignore
echo "venv/" >> .gitignore

# Закоммитить изменения
git add .gitignore
git commit -m "Update .gitignore"
git push origin main
```

## Настройка GitHub для красивого README

### 1. Добавьте скриншоты

Создайте папку `screenshots/` и загрузите скриншоты:

```bash
mkdir screenshots
# Добавьте изображения в эту папку
git add screenshots/
git commit -m "Add screenshots"
git push
```

В README.md используйте:

```markdown
![Главная страница](screenshots/01-main-page.png)
```

### 2. Создайте Wiki

1. Перейдите в Wiki вашего репозитория
2. Создайте страницы:
   - Home (обзор)
   - Installation (установка)
   - User Guide (руководство пользователя)
   - API Documentation (документация API)

### 3. Настройте Issues

Создайте шаблоны для Issues:

1. Settings → Issues → Set up templates
2. Выберите "Bug report" и "Feature request"

## Контрольный список перед публикацией

- [ ] Все файлы добавлены в Git
- [ ] .gitignore настроен правильно
- [ ] README.md содержит всю необходимую информацию
- [ ] Нет секретных ключей в коде (SECRET_KEY должен быть в .env)
- [ ] Все ссылки в документации работают
- [ ] Код запускается без ошибок
- [ ] Тестовые данные подготовлены
- [ ] Лицензия указана (LICENSE файл)
- [ ] Контакты указаны в README

## Альтернатива: GitHub Desktop

Если вы предпочитаете GUI:

1. Скачайте [GitHub Desktop](https://desktop.github.com/)
2. Установите и войдите в аккаунт
3. File → Add Local Repository
4. Выберите папку проекта
5. Введите Initial commit
6. Нажмите "Publish repository"

## SSH ключи (рекомендуется для частых коммитов)

```bash
# Генерация SSH ключа
ssh-keygen -t ed25519 -C "your_email@example.com"

# Копирование ключа (Windows)
type %USERPROFILE%\.ssh\id_ed25519.pub | clip

# Добавление на GitHub
# GitHub → Settings → SSH and GPG keys → New SSH key
# Вставьте скопированный ключ

# Изменение remote на SSH
git remote set-url origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
```

## Готово! 🎉

Ваш проект теперь на GitHub и доступен по адресу:
`https://github.com/YOUR_USERNAME/YOUR_REPO_NAME`

Отправьте эту ссылку в качестве результата тестового задания!

## Дополнительные рекомендации

1. **Обновляйте README** регулярно при добавлении новых функций
2. **Используйте meaningful commit messages** - понятные сообщения коммитов
3. **Создавайте branches** для новых функций
4. **Пишите CHANGELOG** при каждом релизе
5. **Отвечайте на Issues** если проект публичный

## Полезные ссылки

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)
- [Shields.io](https://shields.io/) - для создания badges

