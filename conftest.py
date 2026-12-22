import os
import uuid

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

#генерирует уникального курьера;
#создаёт его через API;
#передаёт данные тестам;
#после завершения теста удаляет созданного курьера.

@pytest.fixture
def courier():
    # Генерируем уникальный логин
    login = f"user_{uuid.uuid4().hex[:8]}"

    courier_data = {
        "login": login,
        "password": "1234",
        "firstName": "Test",
    }

    # Создаём курьера
    create_response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=courier_data,
    )
    assert create_response.status_code == 200, f"Создание курьера провалилось: {create_response.status_code}, {create_response.json()}"
    print(f"Create courier status: {create_response.status_code}")

    # Авторизуемся, чтобы получить ID
    login_response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={"login": login, "password": "1234"},
    )
    assert login_response.status_code == 200, f"Авторизация провалилась: {login_response.status_code}, {login_response.json()}"
    data = login_response.json()

    # Безопасно получаем ID — проверяем наличие ключа
    if 'id' not in data:
        raise AssertionError(f"В ответе авторизации нет поля 'id': {data}")
    courier_id = data['id']
    print(f"Login status: {login_response.status_code}, courier_id: {courier_id}")

    # Передаём данные тестам
    yield {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "id": courier_id,
    }

    # Удаляем курьера в cleanup
    delete_response = requests.delete(f"{BASE_URL}/api/v1/courier/{courier_id}")
    if delete_response.status_code != 200:
        print(f"Предупреждение: удаление курьера {courier_id} не удалось: {delete_response.status_code}")        