import allure

from constants import CANCEL_ORDER_URL, COURIER_URL, LOGIN_URL, ORDERS_URL, REQUEST_TIMEOUT


class ScooterApi:
    def __init__(self, session):
        self.session = session

    def create_courier(self, data):
        with allure.step("Создать курьера"):
            return self.session.post(COURIER_URL, json=data, timeout=REQUEST_TIMEOUT)

    def login(self, data):
        with allure.step("Войти под учётной записью курьера"):
            return self.session.post(LOGIN_URL, json=data, timeout=REQUEST_TIMEOUT)

    def delete_courier(self, courier_id):
        with allure.step("Удалить тестового курьера"):
            return self.session.delete(f"{COURIER_URL}/{courier_id}", timeout=REQUEST_TIMEOUT)

    def create_order(self, data):
        with allure.step("Создать заказ"):
            return self.session.post(ORDERS_URL, json=data, timeout=REQUEST_TIMEOUT)

    def get_orders(self, params):
        with allure.step("Получить список заказов"):
            return self.session.get(ORDERS_URL, params=params, timeout=REQUEST_TIMEOUT)

    def cancel_order(self, track):
        with allure.step("Отменить тестовый заказ по номеру"):
            return self.session.put(
                CANCEL_ORDER_URL, params={"track": track}, timeout=REQUEST_TIMEOUT
            )
