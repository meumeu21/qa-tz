from http import HTTPStatus

import allure
import pytest
import requests


# POST /api/1/item — Создание объявления

@allure.feature("Создание объявления")
@allure.story("Позитивные сценарии")
class TestCreateItemPositive:
    """TC-001 - TC-003 — позитивные сценарии"""

    @allure.title("TC-001: Успешное создание")
    def test_create_item_returns_200(self, base_url, item_payload):
        with allure.step("Отправляем POST /api/1/item с валидным payload"):
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 200 и наличие id в поле status"):
            assert response.status_code == HTTPStatus.OK
            assert "status" in response.json()
            assert (
                " - " in response.json()["status"]
            ), "В статусе должен быть id через ' - '"

    @allure.title("TC-002: Ответ содержит обязательные поля [xfail BUG-001]")
    @pytest.mark.xfail(
        reason="BUG-001: POST возвращает status-строку вместо полного объекта"
    )
    def test_create_item_response_has_all_fields(self, base_url, item_payload):
        with allure.step("Отправляем POST /api/1/item"):
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)
            data = response.json()

        with allure.step("Проверяем наличие всех полей в ответе"):
            assert response.status_code == HTTPStatus.OK
            for field in ["id", "sellerId", "name", "price", "statistics", "createdAt"]:
                assert field in data, f"Отсутствует поле '{field}'"

    @allure.title("TC-003: Данные в ответе совпадают с отправленными")
    def test_create_item_data_matches_payload(self, base_url, item_payload):
        with allure.step("Отправляем POST /api/1/item"):
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)
            assert response.status_code == HTTPStatus.OK
            item_id = response.json()["status"].split(" - ")[1]

        with allure.step("Получаем объявление через GET"):
            item = requests.get(f"{base_url}/api/1/item/{item_id}").json()[0]

        with allure.step("Сравниваем данные с payload"):
            assert item["name"] == item_payload["name"]
            assert item["price"] == item_payload["price"]
            assert item["sellerId"] == item_payload["sellerID"]


@allure.feature("Создание объявления")
@allure.story("Пограничные сценарии")
class TestCreateItemBoundary:
    """TC-004 - TC-007 — пограничные сценарии"""

    @allure.title("TC-004: price = 0 (граничное значение)")
    def test_create_item_price_zero(self, base_url, item_payload):
        with allure.step("Отправляем POST с price=0"):
            item_payload["price"] = 0
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем что сервер вернул 200 или 400"):
            assert response.status_code in (
                HTTPStatus.OK,
                HTTPStatus.BAD_REQUEST,
            ), f"Ожидали 200 или 400, получили {response.status_code}"

    @allure.title("TC-005: sellerId = 999999 (верхняя граница)")
    def test_create_item_seller_id_upper_boundary(self, base_url, item_payload):
        with allure.step("Отправляем POST с sellerID=999999"):
            item_payload["sellerID"] = 999999
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 200"):
            assert response.status_code == HTTPStatus.OK

    @allure.title("TC-006: sellerId = 111111 (нижняя граница)")
    def test_create_item_seller_id_lower_boundary(self, base_url, item_payload):
        with allure.step("Отправляем POST с sellerID=111111"):
            item_payload["sellerID"] = 111111
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 200"):
            assert response.status_code == HTTPStatus.OK

    @allure.title("TC-007: POST не идемпотентен")
    def test_create_item_not_idempotent(self, base_url, item_payload):
        with allure.step("Отправляем два одинаковых POST-запроса"):
            r1 = requests.post(f"{base_url}/api/1/item", json=item_payload)
            r2 = requests.post(f"{base_url}/api/1/item", json=item_payload)
            assert r1.status_code == HTTPStatus.OK
            assert r2.status_code == HTTPStatus.OK

        with allure.step("Проверяем что id разные"):
            id1 = r1.json()["status"].split(" - ")[1]
            id2 = r2.json()["status"].split(" - ")[1]
            assert id1 != id2, "Два одинаковых POST должны создавать разные id"


@allure.feature("Создание объявления")
@allure.story("Негативные сценарии")
class TestCreateItemNegative:
    """TC-008 - TC-015 — негативные сценарии"""

    @allure.title("TC-008: Отсутствует поле `name`")
    def test_create_item_missing_name(self, base_url, item_payload):
        with allure.step("Отправляем POST без поля name"):
            del item_payload["name"]
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-009: Отсутствует поле `price`")
    def test_create_item_missing_price(self, base_url, item_payload):
        with allure.step("Отправляем POST без поля price"):
            del item_payload["price"]
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-010: Отсутствует поле `sellerID`")
    def test_create_item_missing_seller_id(self, base_url, item_payload):
        with allure.step("Отправляем POST без поля sellerID"):
            del item_payload["sellerID"]
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-011: Пустое тело запроса")
    def test_create_item_empty_body(self, base_url):
        with allure.step("Отправляем POST с пустым телом {}"):
            response = requests.post(f"{base_url}/api/1/item", json={})

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-012: Отрицательная цена")
    @pytest.mark.xfail(
        reason="BUG-002: сервер принимает отрицательную цену и возвращает 200"
    )
    def test_create_item_negative_price(self, base_url, item_payload):
        with allure.step("Отправляем POST с price=-100"):
            item_payload["price"] = -100
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-013: Пустое поле `name`")
    def test_create_item_empty_name(self, base_url, item_payload):
        with allure.step("Отправляем POST с name=''"):
            item_payload["name"] = ""
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-014: `price` — строка вместо числа")
    def test_create_item_price_as_string(self, base_url, item_payload):
        with allure.step("Отправляем POST с price='бесплатно'"):
            item_payload["price"] = "бесплатно"
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST

    @allure.title("TC-015: `sellerID` — строка вместо числа")
    def test_create_item_seller_id_as_string(self, base_url, item_payload):
        with allure.step("Отправляем POST с sellerID='abc'"):
            item_payload["sellerID"] = "abc"
            response = requests.post(f"{base_url}/api/1/item", json=item_payload)

        with allure.step("Проверяем статус 400"):
            assert response.status_code == HTTPStatus.BAD_REQUEST
