import allure
import pytest

from data import COLOR_IDS, ORDER_COLORS, generate_order


@allure.feature("Создание заказа")
class TestCreateOrder:
    @pytest.mark.parametrize("colors", ORDER_COLORS, ids=COLOR_IDS)
    @allure.title("Создание заказа возвращает трек-номер ({param_id})")
    def test_create_order_with_color_options_returns_track(self, api, orders_to_cancel, colors):
        order = generate_order(colors)
        response = api.create_order(order)
        track = response.json().get("track")

        if response.status_code == 201:
            orders_to_cancel.append(track)

        assert response.status_code == 201 and type(track) is int
