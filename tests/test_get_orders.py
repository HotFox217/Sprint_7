import allure

from data import ORDERS_PARAMS


@allure.feature("Список заказов")
class TestGetOrders:
    @allure.title("Получение списка заказов")
    def test_get_orders_with_limit_returns_list(self, api):
        response = api.get_orders(ORDERS_PARAMS)

        assert response.status_code == 200 and isinstance(response.json().get("orders"), list)
