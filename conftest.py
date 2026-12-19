import pytest
import requests

from api import ScooterApi
from data import generate_courier, login_data


@pytest.fixture(scope="session")
def api():
    with requests.Session() as session:
        yield ScooterApi(session)


@pytest.fixture
def create_courier(api):
    created = []

    def create(data):
        response = api.create_courier(data)
        if response.status_code == 201:
            created.append(login_data(data))
        return response

    yield create

    for credentials in created:
        response = api.login(credentials)
        response.raise_for_status()
        courier_id = response.json()["id"]
        api.delete_courier(courier_id).raise_for_status()


@pytest.fixture
def registered_courier(create_courier):
    courier = generate_courier()
    create_courier(courier).raise_for_status()
    return courier


@pytest.fixture
def create_order(api):
    tracks = []

    def create(data):
        response = api.create_order(data)
        if response.status_code == 201:
            track = response.json().get("track")
            if type(track) is int:
                tracks.append(track)
        return response

    yield create

    for track in tracks:
        api.cancel_order(track).raise_for_status()
