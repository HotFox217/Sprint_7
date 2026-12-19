import allure
import pytest

from data import (
    COURIER_NOT_FOUND,
    MISSING_LOGIN_DATA,
    REQUIRED_FIELDS,
    generate_courier,
    login_data,
    random_string,
)


@allure.feature("Вход курьера")
class TestLoginCourier:
    @allure.title("Получение ID курьера при входе")
    def test_login_with_valid_data_returns_id(self, api, registered_courier):
        credentials = login_data(registered_courier)
        response = api.login(credentials)

        assert response.status_code == 200 and type(response.json().get("id")) is int

    @pytest.mark.parametrize("field", REQUIRED_FIELDS)
    @allure.title("Вход с ошибкой в поле {field}")
    def test_login_with_incorrect_field_returns_not_found(
        self, api, registered_courier, field
    ):
        credentials = login_data(registered_courier)
        credentials[field] = random_string()
        response = api.login(credentials)

        message = response.json().get("message")
        assert response.status_code == 404 and message == COURIER_NOT_FOUND

    @pytest.mark.parametrize("field", REQUIRED_FIELDS)
    @allure.title("Вход без поля {field}")
    def test_login_without_required_field_returns_bad_request(
        self, api, registered_courier, field
    ):
        credentials = login_data(registered_courier)
        del credentials[field]
        response = api.login(credentials)

        message = response.json().get("message")
        assert response.status_code == 400 and message == MISSING_LOGIN_DATA

    @allure.title("Вход незарегистрированного курьера")
    def test_login_with_unregistered_courier_returns_not_found(self, api):
        credentials = login_data(generate_courier())
        response = api.login(credentials)

        message = response.json().get("message")
        assert response.status_code == 404 and message == COURIER_NOT_FOUND
