import random
import string
from datetime import date, timedelta


COURIER_CREATED = {"ok": True}
LOGIN_TAKEN = "Этот логин уже используется. Попробуйте другой."
MISSING_COURIER_DATA = "Недостаточно данных для создания учетной записи"
MISSING_LOGIN_DATA = "Недостаточно данных для входа"
COURIER_NOT_FOUND = "Учетная запись не найдена"

REQUIRED_FIELDS = ["login", "password"]
ORDER_COLORS = [["BLACK"], ["GREY"], ["BLACK", "GREY"], None]
COLOR_IDS = ["black", "grey", "both", "no-color"]
ORDERS_PARAMS = {"limit": 1}


def random_string():
    return "".join(random.choice(string.ascii_lowercase) for _ in range(10))


def generate_courier():
    return {
        "login": random_string(),
        "password": random_string(),
        "firstName": random_string(),
    }


def login_data(courier):
    return {"login": courier["login"], "password": courier["password"]}


def generate_order(colors):
    order = {
        "firstName": "Иван",
        "lastName": "Тестов",
        "address": "Тестовая улица, 7",
        "metroStation": "4",
        "phone": "+7 000 000 00 00",
        "rentTime": 2,
        "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
        "comment": "Учебный заказ",
    }
    if colors is not None:
        order["color"] = colors
    return order
