# Digital Store

## 📌 Описание проекта
**Digital Store** — это Django REST Framework проект, реализующий API для управления пользователями и цифровыми объектами (приложение `networks`).  
Проект поддерживает аутентификацию через JWT, пагинацию, права доступа и работу с переменными окружения.

---

## ⚙️ Технологии
- Python 3.12
- Django
- Django REST Framework
- PostgreSQL 


---

## 📂 Структура проекта
- `config/` — основные настройки проекта (urls, settings, wsgi, asgi).
- `users/` — приложение для управления пользователями.
- `networks/` — приложение для работы с цифровыми объектами (модели, сериализация, API).
- `requirements.txt` — список зависимостей.
- `.env.example` — пример конфигурации переменных окружения.
- `.gitignore` — исключённые из Git файлы.

---

## 🚀 Установка и запуск

### 1. Клонирование репозитория
```bash
git clone <your-repo-url>
cd Digital_store
```

### 2. Создание и активация виртуального окружения
```bash
python -m venv venv
source venv/bin/activate   # для Linux/Mac
venv\Scripts\activate    # для Windows
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения
Скопируйте файл `.env.example` и создайте `.env`:
```bash
cp .env.example .env
```
Укажите свои данные для подключения к БД и настройте секретные ключи.

### 5. Применение миграций
```bash
python manage.py migrate
```

### 6. Создание суперпользователя
```bash
python manage.py createsuperuser
```

### 7. Запуск сервера разработки
```bash
python manage.py runserver
```

---


## 🔑 Переменные окружения
В `.env` указываются:
- `SECRET_KEY` — секретный ключ Django
- `DEBUG` — режим отладки (`True` / `False`)
- Данные для подключения к базе (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`)

---

## 📌 Возможности API
- Регистрация  пользователей
- Управление цифровыми объектами (`networks`)
- Ограничение доступа на основе ролей и владельцев
- Пагинация и фильтрация

---

## 📝 Лицензия
Проект предназначен для учебных целей.
