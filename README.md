# User Management API

API для управления пользователями с валидацией email, хешированием паролей и проверкой уникальности логинов.

## Возможности

- ✅ Создание пользователей с обязательными полями (Имя, Фамилия, Логин, Email, Пароль)
- ✅ Валидация email адресов
- ✅ Хеширование паролей с использованием bcrypt
- ✅ Проверка уникальности логина (username)
- ✅ Сохранение пользователей в базу данных SQLite
- ✅ Автоматическая документация API (Swagger UI)

## Установка

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Запуск

Запустите сервер:
```bash
python main.py
```

Или используйте uvicorn напрямую:
```bash
uvicorn main:app --reload
```

Сервер будет доступен по адресу: `http://localhost:8000`

## Документация API

После запуска сервера документация доступна по адресам:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Эндпоинты

### POST /api/users - Создание пользователя

Создает нового пользователя с валидацией и хешированием пароля.

**Обязательные поля:**
- `first_name` (string) - Имя пользователя
- `last_name` (string) - Фамилия пользователя
- `username` (string) - Логин пользователя (уникальный, минимум 3 символа)
- `email` (string) - Email пользователя (валидируется)
- `password` (string) - Пароль пользователя (минимум 8 символов)

**Пример запроса:**
```bash
curl -X POST "http://localhost:8000/api/users" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Иван",
    "last_name": "Иванов",
    "username": "ivan_ivanov",
    "email": "ivan@example.com",
    "password": "securepassword123"
  }'
```

**Пример ответа (201 Created):**
```json
{
  "id": 1,
  "first_name": "Иван",
  "last_name": "Иванов",
  "username": "ivan_ivanov",
  "email": "ivan@example.com"
}
```

**Возможные ошибки:**
- `400 Bad Request` - Пользователь с таким логином уже существует
- `422 Unprocessable Entity` - Ошибка валидации данных (неверный email, короткий пароль и т.д.)

### GET /api/users/{user_id} - Получить пользователя

Получает информацию о пользователе по ID.

**Пример запроса:**
```bash
curl -X GET "http://localhost:8000/api/users/1"
```

### GET /api/users - Получить список пользователей

Получает список всех пользователей с пагинацией.

**Параметры:**
- `skip` (int, optional) - Количество пропускаемых записей (по умолчанию: 0)
- `limit` (int, optional) - Максимальное количество записей (по умолчанию: 100)

**Пример запроса:**
```bash
curl -X GET "http://localhost:8000/api/users?skip=0&limit=10"
```

## Валидация

### Email
- Проверяется корректность формата email адреса
- Используется библиотека pydantic с типом EmailStr

### Пароль
- Минимальная длина: 8 символов
- Хешируется с использованием bcrypt перед сохранением в БД
- Никогда не возвращается в ответах API

### Логин (username)
- Минимальная длина: 3 символа
- Максимальная длина: 50 символов
- Может содержать только буквы, цифры, дефис и подчеркивание
- Должен быть уникальным

## Структура проекта

```
.
├── main.py           # Основной файл приложения с API эндпоинтами
├── database.py       # Модели базы данных и настройки SQLAlchemy
├── schemas.py        # Pydantic схемы для валидации данных
├── auth.py           # Функции для хеширования паролей
├── requirements.txt  # Зависимости проекта
├── README.md         # Документация
└── users.db          # База данных SQLite (создается автоматически)
```

## Технологии

- **FastAPI** - современный веб-фреймворк для создания API
- **SQLAlchemy** - ORM для работы с базой данных
- **Pydantic** - валидация данных
- **Passlib + Bcrypt** - хеширование паролей
- **SQLite** - база данных

## Безопасность

- Пароли хешируются с использованием bcrypt
- Пароли никогда не возвращаются в ответах API
- Email адреса валидируются
- Проверяется уникальность логинов и email
- Используется защита от SQL-инъекций через ORM

## Примеры использования

### Python (requests)

```python
import requests

# Создание пользователя
response = requests.post(
    "http://localhost:8000/api/users",
    json={
        "first_name": "Петр",
        "last_name": "Петров",
        "username": "petr_petrov",
        "email": "petr@example.com",
        "password": "mypassword123"
    }
)

if response.status_code == 201:
    user = response.json()
    print(f"Пользователь создан: {user}")
else:
    print(f"Ошибка: {response.json()}")
```

### JavaScript (fetch)

```javascript
// Создание пользователя
fetch('http://localhost:8000/api/users', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    first_name: 'Мария',
    last_name: 'Сидорова',
    username: 'maria_sidorova',
    email: 'maria@example.com',
    password: 'securepass456'
  })
})
.then(response => response.json())
.then(data => console.log('Пользователь создан:', data))
.catch(error => console.error('Ошибка:', error));
```
