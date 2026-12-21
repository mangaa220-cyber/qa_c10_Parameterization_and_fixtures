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
            login = "non_existent_user"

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
