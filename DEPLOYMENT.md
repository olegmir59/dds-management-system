# Руководство по развертыванию

## Развертывание для разработки

См. [QUICKSTART.md](QUICKSTART.md) для быстрого запуска в режиме разработки.

---

## Развертывание для продакшена

### Требования

- Python 3.8+
- PostgreSQL 12+ (рекомендуется) или MySQL 8+
- Nginx или Apache
- Gunicorn или uWSGI
- Supervisor или systemd (для управления процессами)

---

## Вариант 1: Развертывание на Linux (Ubuntu/Debian)

### Шаг 1: Подготовка сервера

```bash
# Обновление системы
sudo apt update
sudo apt upgrade -y

# Установка зависимостей
sudo apt install python3-pip python3-venv nginx postgresql postgresql-contrib -y
```

### Шаг 2: Настройка PostgreSQL

```bash
# Вход в PostgreSQL
sudo -u postgres psql

# Создание базы данных и пользователя
CREATE DATABASE dds_db;
CREATE USER dds_user WITH PASSWORD 'your_secure_password';
ALTER ROLE dds_user SET client_encoding TO 'utf8';
ALTER ROLE dds_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE dds_user SET timezone TO 'Europe/Moscow';
GRANT ALL PRIVILEGES ON DATABASE dds_db TO dds_user;
\q
```

### Шаг 3: Клонирование проекта

```bash
# Создание директории для проекта
sudo mkdir -p /var/www/dds
cd /var/www/dds

# Клонирование репозитория
sudo git clone <URL_репозитория> .
sudo chown -R $USER:$USER /var/www/dds
```

### Шаг 4: Настройка виртуального окружения

```bash
# Создание и активация виртуального окружения
python3 -m venv venv
source venv/bin/activate

# Установка зависимостей
pip install --upgrade pip
pip install -r requirements.txt
pip install gunicorn psycopg2-binary python-decouple
```

### Шаг 5: Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```bash
nano .env
```

Содержимое `.env`:

```env
# Django
SECRET_KEY=your_very_secret_key_here_change_me
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com,127.0.0.1

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=dds_db
DB_USER=dds_user
DB_PASSWORD=your_secure_password
DB_HOST=localhost
DB_PORT=5432

# Static and Media
STATIC_URL=/static/
STATIC_ROOT=/var/www/dds/staticfiles/
MEDIA_URL=/media/
MEDIA_ROOT=/var/www/dds/media/
```

### Шаг 6: Обновление settings.py

Добавьте в начало `dds_project/settings.py`:

```python
from decouple import config, Csv

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=Csv())

DATABASES = {
    'default': {
        'ENGINE': config('DB_ENGINE', default='django.db.backends.sqlite3'),
        'NAME': config('DB_NAME', default=BASE_DIR / 'db.sqlite3'),
        'USER': config('DB_USER', default=''),
        'PASSWORD': config('DB_PASSWORD', default=''),
        'HOST': config('DB_HOST', default=''),
        'PORT': config('DB_PORT', default=''),
    }
}

STATIC_ROOT = config('STATIC_ROOT', default=BASE_DIR / 'staticfiles')
MEDIA_ROOT = config('MEDIA_ROOT', default=BASE_DIR / 'media')
```

### Шаг 7: Миграции и статика

```bash
# Применение миграций
python manage.py makemigrations
python manage.py migrate

# Сбор статических файлов
python manage.py collectstatic --noinput

# Создание суперпользователя
python manage.py createsuperuser
```

### Шаг 8: Настройка Gunicorn

Создайте файл `gunicorn_config.py`:

```python
bind = "127.0.0.1:8000"
workers = 3
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2
loglevel = "info"
errorlog = "/var/log/gunicorn/error.log"
accesslog = "/var/log/gunicorn/access.log"
```

Создайте директорию для логов:

```bash
sudo mkdir -p /var/log/gunicorn
sudo chown $USER:$USER /var/log/gunicorn
```

### Шаг 9: Systemd сервис для Gunicorn

Создайте файл сервиса:

```bash
sudo nano /etc/systemd/system/dds.service
```

Содержимое:

```ini
[Unit]
Description=DDS Gunicorn daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/dds
Environment="PATH=/var/www/dds/venv/bin"
ExecStart=/var/www/dds/venv/bin/gunicorn \
    --config /var/www/dds/gunicorn_config.py \
    dds_project.wsgi:application

[Install]
WantedBy=multi-user.target
```

Настройка прав и запуск:

```bash
sudo chown -R www-data:www-data /var/www/dds
sudo systemctl start dds
sudo systemctl enable dds
sudo systemctl status dds
```

### Шаг 10: Настройка Nginx

Создайте конфигурацию Nginx:

```bash
sudo nano /etc/nginx/sites-available/dds
```

Содержимое:

```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    client_max_body_size 20M;

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        alias /var/www/dds/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias /var/www/dds/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }
}
```

Активация конфигурации:

```bash
sudo ln -s /etc/nginx/sites-available/dds /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Шаг 11: SSL сертификат (рекомендуется)

Установка Certbot:

```bash
sudo apt install certbot python3-certbot-nginx -y
```

Получение сертификата:

```bash
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

---

## Вариант 2: Развертывание с Docker

### Dockerfile

Создайте `Dockerfile`:

```dockerfile
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/

RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "dds_project.wsgi:application"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      POSTGRES_DB: dds_db
      POSTGRES_USER: dds_user
      POSTGRES_PASSWORD: your_secure_password
    restart: unless-stopped

  web:
    build: .
    command: gunicorn dds_project.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - .:/app
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "80:80"
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:
  static_volume:
  media_volume:
```

### Запуск Docker

```bash
docker-compose up -d --build
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

---

## Вариант 3: Развертывание на Heroku

### Подготовка

Установите Heroku CLI:

```bash
# macOS
brew tap heroku/brew && brew install heroku

# Ubuntu
curl https://cli-assets.heroku.com/install-ubuntu.sh | sh
```

### Необходимые файлы

**Procfile:**

```
web: gunicorn dds_project.wsgi --log-file -
```

**runtime.txt:**

```
python-3.11.0
```

**requirements.txt (дополнить):**

```
dj-database-url
whitenoise
gunicorn
psycopg2-binary
```

### Настройка settings.py для Heroku

Добавьте в `settings.py`:

```python
import dj_database_url

# Heroku settings
if 'DATABASE_URL' in os.environ:
    DATABASES = {
        'default': dj_database_url.config(conn_max_age=600, ssl_require=True)
    }

# Whitenoise для статики
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

### Развертывание

```bash
# Вход в Heroku
heroku login

# Создание приложения
heroku create your-app-name

# Добавление PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Настройка переменных окружения
heroku config:set SECRET_KEY='your_secret_key'
heroku config:set DEBUG=False

# Деплой
git push heroku main

# Миграции
heroku run python manage.py migrate
heroku run python manage.py createsuperuser

# Открытие приложения
heroku open
```

---

## Безопасность в продакшене

### Checklist безопасности

- [ ] `DEBUG = False`
- [ ] Измените `SECRET_KEY`
- [ ] Настройте `ALLOWED_HOSTS`
- [ ] Используйте HTTPS (SSL/TLS)
- [ ] Настройте CORS при необходимости
- [ ] Ограничьте доступ к админ-панели по IP (опционально)
- [ ] Регулярно обновляйте зависимости
- [ ] Настройте backup базы данных
- [ ] Используйте сильные пароли
- [ ] Настройте логирование
- [ ] Ограничьте размер загружаемых файлов

### Дополнительные настройки Django

```python
# settings.py для продакшена

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

---

## Мониторинг и поддержка

### Логирование

```python
# settings.py

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/var/log/dds/django.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

### Backup базы данных

```bash
# PostgreSQL
pg_dump -U dds_user dds_db > backup_$(date +%Y%m%d).sql

# Восстановление
psql -U dds_user dds_db < backup_20250115.sql
```

### Автоматический backup (crontab)

```bash
0 2 * * * /usr/bin/pg_dump -U dds_user dds_db > /backups/dds_backup_$(date +\%Y\%m\%d).sql
```

---

## Troubleshooting

### Проблема: Статические файлы не загружаются

```bash
python manage.py collectstatic --noinput
sudo chown -R www-data:www-data /var/www/dds/staticfiles
```

### Проблема: 502 Bad Gateway

Проверьте статус Gunicorn:

```bash
sudo systemctl status dds
sudo journalctl -u dds -f
```

### Проблема: Ошибка подключения к БД

Проверьте настройки PostgreSQL:

```bash
sudo systemctl status postgresql
sudo nano /etc/postgresql/*/main/pg_hba.conf
```

---

## Дополнительные ресурсы

- [Django Deployment Checklist](https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

