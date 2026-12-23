import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

class TestCourierLogin:

    @pytest.mark.parametrize(
        "login_type, password_type, expected_status",
        [
            ("valid", "valid", 200),
            ("missing", "valid", 400),
            ("valid", "missing", 400),
            ("invalid", "valid", 404),
        ],
    )
    def test_courier_login(self, courier, login_type, password_type, expected_status):
        # Подготовка данных для запроса
        if login_type == "valid":
            login = courier['login']
        elif login_type == "missing":
            login = None
        elif login_type == "invalid":
            login = "No_NAME_user"

        if password_type == "valid":
            password = courier['password']
        elif password_type == "missing":
            password = None

        payload = {
            "login": login,
            "password": password,
        }

        # Отправка запроса
        response = requests.post(
            f"{BASE_URL}/api/v1/courier/login",
            json=payload,
        )

        # Проверка статуса — если не совпадает, тест сразу падает
        assert response.status_code == expected_status, f"Ожидался статус {expected_status}, получен {response.status_code}"

        # Безопасный парсинг JSON
        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            data = {}

        # Ветвление строго по expected_status — мы уже знаем, что статус верный
        if expected_status == 200:
            # Успех: проверяем, что есть JSON и поле id
            assert isinstance(data, dict), "При статусе 200 ответ должен быть JSON-объектом"
            assert 'id' in data, "При успехе (200) в ответе обязательно должно быть поле 'id'"
            print(f"Успешная авторизация, ID: {data['id']}")

        elif 400 <= expected_status < 500:
            # Ошибки клиента (400, 404): ищем текст ошибки
            error_text = (
                data.get('message') or
                data.get('error') or
                data.get('detail') or
                response.text
            )
            assert error_text, f"При статусе {expected_status} не найдено сообщение об ошибке"
            assert error_text.strip(), f"Сообщение об ошибке пустое или состоит только из пробелов"
            print(f"Ошибка клиента ({expected_status}): {error_text}")

        elif expected_status >= 500:
            # Ошибки сервера (500, 504): проверяем, что ответ не пустой
            assert response.text, f"При ошибке сервера ({expected_status}) ответ пустой"
            print(f"Ошибка сервера ({expected_status}): {response.text[:100]}") 

#assert response.status_code == expected_status, f"Ожидался {expected_status}, получен {response.status_code}"

#data = response.json()

#if expected_status == 200:
 #   assert 'id' in data, "В ответе отсутствует поле id"
  #  courier_id = data['id']
   # print(f"Успешная авторизация, ID: {courier_id}")
#else:
 #   assert 'message' in data, "В ответе об ошибке нет поля message"
  #  if expected_status == 400:
   #     assert "Неверные данные" in data['message'] or "Обязательное поле" in data['message'], f"Неожиданное сообщение: {data['message']}"
    #    print(f"Ошибка 400: {data['message']}")
    #elif expected_status == 404:
     #   assert "Не найден" in data['message'], f"Неожиданное сообщение: {data['message']}"
      #  print(f"Ошибка 404: {data['message']}") 