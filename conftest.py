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
    # TODO: сгенерируйте уникальный логин курьера.
    # Например, используйте uuid.
    login = f"user_{uuid.uuid4().hex[:8]}"

    courier_data = {
        "login": login,
        "password": "1234",
        "firstName": "Test",
    }

    # TODO: создайте курьера через POST /api/v1/courier.
    # Сохраните ответ, чтобы убедиться, что создание прошло успешно.
    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=courier_data,
    )
    print(f"Create courier status: {response.status_code}, response: {response.json()}")
    # TODO: получите id созданного курьера.
    # Для этого используйте POST /api/v1/courier/login
    # с login и password из courier_data.
    #
    # login_response = requests.post(...)
    # courier_id = login_response.json()["id"]
    Login_response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login,
            "password": "1234"
        },
    )
    print(f"Login status: {Login_response.status_code}, response: {Login_response.json()}")
    courier_id = Login_response.json()["id"]

    # TODO: передайте в тест данные, необходимые для авторизации.
    yield {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "id": courier_id,
    }
    Delete_response = requests.delete(
            f"{BASE_URL}/api/v1/courier/{courier_id}"
        )
       