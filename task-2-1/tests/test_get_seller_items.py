from http import HTTPStatus

import allure
import pytest
import requests


# GET /api/1/:sellerID/item — Получение всех объявлений продавца

@allure.feature("Получение объявлений по sellerId")
@allure.story("Позитивные сценарии")
class TestGetSellerItemsPositive:
    """TC-024 - TC-027 — позитивные сценарии"""

    @allure.title("TC-024: Получение списка")
    def test_get_seller_items_returns_list(self, base_url, created_item):
        with allure.step(f"GET /api/1/{created_item['sellerId']}/item"):
            response = requests.get(f"{base_url}/api/1/{created_item['sellerId']}/item")

        with allure.step("Проверяем статус 200 и что ответ — массив"):
            assert response.status_code == HTTPStatus.OK
            assert isinstance(response.json(), list), "Ответ должен быть массивом"

    @allure.title("TC-025: Все элементы принадлежат продавцу")
    def test_get_seller_items_all_belong_to_seller(self, base_url, created_item):
        seller_id = created_item["sellerId"]

        with allure.step(f"GET /api/1/{seller_id}/item"):
            response = requests.get(f"{base_url}/api/1/{seller_id}/item")
            items = response.json()

        with allure.step("Проверяем sellerId у каждого элемента"):
            assert response.status_code == HTTPStatus.OK
            for item in items:
                assert (
                    item["sellerId"] == seller_id
                ), f"Объявление {item['id']} принадлежит другому продавцу: {item['sellerId']}"

    @allure.title("TC-026: Продавец без объявлений")
    def test_get_seller_items_no_items(self, base_url, unique_seller_id):
        with allure.step(f"GET /api/1/{unique_seller_id}/item"):
            response = requests.get(f"{base_url}/api/1/{unique_seller_id}/item")

        with allure.step("Проверяем статус 200 или 404"):
            assert response.status_code in (HTTPStatus.OK, HTTPStatus.NOT_FOUND)
            if response.status_code == HTTPStatus.OK:
                assert isinstance(response.json(), list), "Ответ должен быть массивом"

    @allure.title("TC-027: Поля элементов списка корректны")
    def test_get_seller_items_fields(self, base_url, created_item):
        seller_id = created_item["sellerId"]

        with allure.step(f"GET /api/1/{seller_id}/item"):
            response = requests.get(f"{base_url}/api/1/{seller_id}/item")
            items = response.json()

        with allure.step("Проверяем поля каждого элемента"):
            assert response.status_code == HTTPStatus.OK
            assert len(items) > 0, "Список не должен быть пустым"
            for item in items:
                for field in [
                    "id",
                    "sellerId",
                    "name",
                    "price",
                    "statistics",
                    "createdAt",
                ]:
                    assert field in item, f"Отсутствует поле '{field}'"


@allure.feature("Получение объявлений по sellerId")
@allure.story("Негативные сценарии")
class TestGetSellerItemsNegative:
    """TC-028 - TC-029 — негативные сценарии"""

    @allure.title("TC-028: `sellerID` как строка")
    def test_get_seller_items_string_seller_id(self, base_url):
        with allure.step("GET /api/1/abc/item"):
            response = requests.get(f"{base_url}/api/1/abc/item")

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-029: `sellerID` отрицательный [xfail BUG-003]")
    @pytest.mark.xfail(
        reason="BUG-003: сервер принимает отрицательный sellerID и возвращает 200"
    )
    def test_get_seller_items_negative_seller_id(self, base_url):
        with allure.step("GET /api/1/-1/item"):
            response = requests.get(f"{base_url}/api/1/-1/item")

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST
