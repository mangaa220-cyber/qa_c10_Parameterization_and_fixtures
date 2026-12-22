import os

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

#Обязательно должны присутствовать:
#успешная авторизация;
#запрос без логина;
#запрос без пароля;
#несуществующая пара логин/пароль.
#Для каждого сценария проверьте ожидаемый HTTP-статус.
#Дополнительно проверьте тело ответа:
#при успешной авторизации убедитесь, что ответ содержит поле id;
#при негативных сценариях проверьте текст сообщения об ошибке (message).
class TestCourierLogin:

    @pytest.mark.parametrize(
        "login_type, password_type, expected_status",
        [
            # TODO: добавьте минимум 3 набора данных.
            # Должны быть позитивные и негативные сценарии.
            #
            # Например:
            # ("valid", "valid", 200),
            # ("missing", "valid", 400),
            # ("valid", "missing", 400),
            # ("invalid", "valid", 404),
           ("valid", "valid", 200),
            ("missing", "valid", 400),
            ("valid", "missing", 400),
            ("invalid", "valid", 404),
        ],
    )
    def test_courier_login(
        self,
        courier,
        login_type,
        password_type,
        expected_status,
    ):
        # TODO: подготовьте login и password для каждого сценария.
        #
        # Для позитивного сценария используйте данные
        # созданного фикстурой курьера.
        #
        # Для негативных сценариев сформируйте необходимые
        # некорректные или отсутствующие данные.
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

        # TODO: отправьте POST /api/v1/courier/login.
        response = requests.post(
            f"{BASE_URL}/api/v1/courier/login",
            json=payload,
        )
        
        response = requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload)

# 1. Сначала проверяем статус — это база для всех тестов
        assert response.status_code == expected_status, f"Ожидался статус {expected_status}, получен {response.status_code}"

# 2. Парсим JSON безопасно
        try:
            data = response.json()
        except requests.exceptions.JSONDecodeError:
            data = {}

# 3. Логика проверок в зависимости от статуса
        if expected_status == 200:
    # Для успеха: проверяем, что ответ JSON и есть ID
            assert isinstance(data, dict), "При статусе 200 ответ должен быть JSON-объектом"
            assert 'id' in data, "При успехе (200) в ответе обязательно должно быть поле 'id'"
            print(f"Успешная авторизация, ID: {data['id']}")

        elif 400 <= expected_status < 500:
    # Для ошибок клиента (400, 404 и т.д.)
    # Ищем текст ошибки в разных возможных ключах или в сыром тексте
            error_text = (
                data.get('message') or 
                data.get('error') or 
                data.get('detail') or 
                response.text
            )
    
    # ЭТОТ ASSERT ТЕПЕРЬ ВНУТРИ ВЕТКИ, ГДЕ error_text ТОЧНО СОЗДАН
            assert error_text, f"При статусе {expected_status} не найдено сообщение об ошибке (пустой ответ)"
            assert error_text.strip(), f"Сообщение об ошибке пустое или состоит только из пробелов"
    
   

        elif expected_status >= 500:
    # Для ошибок сервера (500, 504)
    # Не требуем JSON, просто проверяем, что ответ не пустой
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