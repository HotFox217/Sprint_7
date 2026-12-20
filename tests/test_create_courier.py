import allure
import pytest

from data import (
    COURIER_CREATED,
    LOGIN_TAKEN,
    MISSING_COURIER_DATA,
    REQUIRED_FIELDS,
    generate_courier,
)


@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Регистрация нового курьера")
    def test_create_courier_with_valid_data_returns_ok(self, api, couriers_to_delete):
        courier = generate_courier()
        response = api.create_courier(courier)

        if response.status_code == 201:
            couriers_to_delete.append(courier)

        assert response.status_code == 201 and response.json() == COURIER_CREATED

    @allure.title("Повторная регистрация с теми же данными")
    def test_create_courier_with_same_data_returns_conflict(
        self, api, registered_courier
    ):
        response = api.create_courier(registered_courier)

        message = response.json().get("message")
        assert response.status_code == 409 and message == LOGIN_TAKEN

    @allure.title("Регистрация с занятым логином и другим паролем")
    def test_create_courier_with_existing_login_returns_conflict(
        self, api, registered_courier
    ):
        courier = generate_courier()
        courier["login"] = registered_courier["login"]
        response = api.create_courier(courier)

        message = response.json().get("message")
        assert response.status_code == 409 and message == LOGIN_TAKEN

    @pytest.mark.parametrize("field", REQUIRED_FIELDS)
    @allure.title("Регистрация без поля {field}")
    def test_create_courier_without_required_field_returns_bad_request(self, api, field):
        courier = generate_courier()
        del courier[field]
        response = api.create_courier(courier)

        message = response.json().get("message")
        assert response.status_code == 400 and message == MISSING_COURIER_DATA
