"""
Примеры тестирования API
Запустите сервер перед выполнением тестов: python main.py
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def test_create_user():
    """Тест создания пользователя"""
    print("\n=== Тест 1: Создание пользователя ===")
    
    user_data = {
        "first_name": "Иван",
        "last_name": "Иванов",
        "username": "ivan_ivanov",
        "email": "ivan@example.com",
        "password": "securepassword123"
    }
    
    response = requests.post(f"{BASE_URL}/api/users", json=user_data)
    
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 201:
        print("✅ Пользователь успешно создан")
    else:
        print("❌ Ошибка при создании пользователя")


def test_duplicate_user():
    """Тест создания дубликата пользователя"""
    print("\n=== Тест 2: Попытка создания дубликата ===")
    
    user_data = {
        "first_name": "Иван",
        "last_name": "Иванов",
        "username": "ivan_ivanov",  # Тот же логин
        "email": "ivan2@example.com",
        "password": "securepassword123"
    }
    
    response = requests.post(f"{BASE_URL}/api/users", json=user_data)
    
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 400:
        print("✅ Дубликат корректно отклонен")
    else:
        print("❌ Ошибка: дубликат не был отклонен")


def test_invalid_email():
    """Тест с невалидным email"""
    print("\n=== Тест 3: Невалидный email ===")
    
    user_data = {
        "first_name": "Петр",
        "last_name": "Петров",
        "username": "petr_petrov",
        "email": "invalid-email",  # Невалидный email
        "password": "securepassword123"
    }
    
    response = requests.post(f"{BASE_URL}/api/users", json=user_data)
    
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 422:
        print("✅ Невалидный email корректно отклонен")
    else:
        print("❌ Ошибка: невалидный email не был отклонен")


def test_short_password():
    """Тест с коротким паролем"""
    print("\n=== Тест 4: Короткий пароль ===")
    
    user_data = {
        "first_name": "Мария",
        "last_name": "Сидорова",
        "username": "maria_sidorova",
        "email": "maria@example.com",
        "password": "123"  # Слишком короткий пароль
    }
    
    response = requests.post(f"{BASE_URL}/api/users", json=user_data)
    
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 422:
        print("✅ Короткий пароль корректно отклонен")
    else:
        print("❌ Ошибка: короткий пароль не был отклонен")


def test_get_users():
    """Тест получения списка пользователей"""
    print("\n=== Тест 5: Получение списка пользователей ===")
    
    response = requests.get(f"{BASE_URL}/api/users")
    
    print(f"Статус: {response.status_code}")
    print(f"Количество пользователей: {len(response.json())}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 200:
        print("✅ Список пользователей получен")
    else:
        print("❌ Ошибка при получении списка")


def test_create_valid_user():
    """Тест создания валидного пользователя"""
    print("\n=== Тест 6: Создание второго валидного пользователя ===")
    
    user_data = {
        "first_name": "Анна",
        "last_name": "Смирнова",
        "username": "anna_smirnova",
        "email": "anna@example.com",
        "password": "strongpassword456"
    }
    
    response = requests.post(f"{BASE_URL}/api/users", json=user_data)
    
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 201:
        print("✅ Второй пользователь успешно создан")
        return response.json()['id']
    else:
        print("❌ Ошибка при создании пользователя")
        return None


def test_get_user_by_id(user_id):
    """Тест получения пользователя по ID"""
    print(f"\n=== Тест 7: Получение пользователя по ID {user_id} ===")
    
    response = requests.get(f"{BASE_URL}/api/users/{user_id}")
    
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    
    if response.status_code == 200:
        print("✅ Пользователь найден")
    else:
        print("❌ Ошибка при получении пользователя")


if __name__ == "__main__":
    print("=" * 60)
    print("Тестирование User Management API")
    print("=" * 60)
    print("\nУбедитесь, что сервер запущен: python main.py")
    print("Нажмите Enter для начала тестирования...")
    input()
    
    try:
        # Проверка доступности сервера
        response = requests.get(BASE_URL)
        print(f"\n✅ Сервер доступен: {BASE_URL}")
        
        # Запуск тестов
        test_create_user()
        test_duplicate_user()
        test_invalid_email()
        test_short_password()
        test_get_users()
        user_id = test_create_valid_user()
        if user_id:
            test_get_user_by_id(user_id)
        
        print("\n" + "=" * 60)
        print("Тестирование завершено!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Ошибка: Не удается подключиться к серверу {BASE_URL}")
        print("Убедитесь, что сервер запущен: python main.py")
