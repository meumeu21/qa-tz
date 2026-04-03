import random
import pytest
import requests


BASE_URL = "https://qa-internship.avito.com"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def unique_seller_id():
    return random.randint(111111, 999999)


@pytest.fixture
def item_payload(unique_seller_id):
    return {
        "sellerID": unique_seller_id,
        "name": "Test Item",
        "price": 1500,
        "statistics": {
            "likes": 10,
            "viewCount": 200,
            "contacts": 15,
        },
    }


@pytest.fixture
def created_item(base_url, item_payload):
    response = requests.post(f"{base_url}/api/1/item", json=item_payload)
    assert (
        response.status_code == 200
    ), f"Не удалось создать объявление: {response.status_code} {response.text}"

    item_id = response.json()["status"].split(" - ")[1]

    get_response = requests.get(f"{base_url}/api/1/item/{item_id}")
    assert (
        get_response.status_code == 200
    ), f"Не удалось получить созданное объявление: {get_response.status_code}"
    return get_response.json()[0]
