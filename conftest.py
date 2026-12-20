import pytest
import requests

from api import ScooterApi
from data import generate_courier, login_data


@pytest.fixture(scope="session")
def api():
    with requests.Session() as session:
        yield ScooterApi(session)


@pytest.fixture
def couriers_to_delete(api):
    couriers = []
    yield couriers

    for courier in couriers:
        response = api.login(login_data(courier))
        response.raise_for_status()
        courier_id = response.json()["id"]
        api.delete_courier(courier_id).raise_for_status()


@pytest.fixture
def registered_courier(api, couriers_to_delete):
    courier = generate_courier()
    api.create_courier(courier).raise_for_status()
    couriers_to_delete.append(courier)
    return courier


@pytest.fixture
def orders_to_cancel(api):
    tracks = []
    yield tracks

    for track in tracks:
        if type(track) is int:
            api.cancel_order(track).raise_for_status()
