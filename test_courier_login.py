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
            ("valid", "missing", 504),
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
        
        # TODO: проверьте ожидаемый статус ответа.
        assert response.status_code == expected_status
        # Вместо: data = response.json()

        if response.content:  # Проверяем, есть ли вообще тело ответа
                try:
                    data = response.json()
                except requests.exceptions.JSONDecodeError:
        # Если не JSON — сохраняем как текст для отладки
                    data = {"raw_text": response.text}
                    print(f"Не JSON ответ (статус {response.status_code}): {response.text[:200]}")
        else:
            data = {"raw_text": ""}
            print("Пустой ответ от сервера") 
        
        if response.status_code == 200:
            assert 'id' in data, f"Отсустсвует ID"
            print(f"Успешная авторизация, ID: {data['id']}")
        elif response.status_code == 400:
            assert 'message' in data, f"Введите логин"
            print(f'{data['message']}')
        elif response.status_code == 504:
            assert 'message' in data, f"Введите пароль"
            print(f'{data['message']}')
        elif response.status_code == 404:
            assert 'message' in data, f"Введен несуществующий логин, ошибка 404"
            print(f'{data['message']}')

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