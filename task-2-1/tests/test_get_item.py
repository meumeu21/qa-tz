from http import HTTPStatus

import allure
import requests


# GET /api/1/item/:id — Получение объявления по id

@allure.feature("Получение объявления по id")
@allure.story("Позитивные сценарии")
class TestGetItemPositive:
    """TC-016 - TC-020 — позитивные сценарии"""

    @allure.title("TC-016: Получение существующего объявления")
    def test_get_item_returns_200(self, base_url, created_item):
        with allure.step(f"GET /api/1/item/{created_item['id']}"):
            response = requests.get(f"{base_url}/api/1/item/{created_item['id']}")

        with allure.step("Проверяем статус 200"):
            assert response.status_code == HTTPStatus.OK

    @allure.title("TC-017: Ответ содержит все поля")
    def test_get_item_response_has_all_fields(self, base_url, created_item):
        with allure.step("GET /api/1/item/:id"):
            response = requests.get(f"{base_url}/api/1/item/{created_item['id']}")
            item = response.json()[0]

        with allure.step("Проверяем наличие всех полей"):
            assert response.status_code == HTTPStatus.OK
            for field in ["id", "sellerId", "name", "price", "statistics", "createdAt"]:
                assert field in item, f"Отсутствует поле '{field}'"

    @allure.title("TC-018: Данные совпадают с созданными")
    def test_get_item_data_matches_created(self, base_url, created_item, item_payload):
        with allure.step("GET /api/1/item/:id"):
            response = requests.get(f"{base_url}/api/1/item/{created_item['id']}")
            item = response.json()[0]

        with allure.step("Сравниваем данные с payload создания"):
            assert response.status_code == HTTPStatus.OK
            assert item["id"] == created_item["id"]
            assert item["name"] == item_payload["name"]
            assert item["price"] == item_payload["price"]
            assert item["sellerId"] == item_payload["sellerID"]

    @allure.title("TC-019: Поле `statistics` содержит нужные поля")
    def test_get_item_statistics_has_all_fields(self, base_url, created_item):
        with allure.step("GET /api/1/item/:id"):
            response = requests.get(f"{base_url}/api/1/item/{created_item['id']}")
            statistics = response.json()[0]["statistics"]

        with allure.step("Проверяем поля statistics"):
            assert response.status_code == HTTPStatus.OK
            for field in ["likes", "viewCount", "contacts"]:
                assert field in statistics, f"В statistics отсутствует поле '{field}'"

    @allure.title("TC-020: GET детерминирован")
    def test_get_item_is_deterministic(self, base_url, created_item):
        with allure.step("Отправляем два одинаковых GET-запроса"):
            r1 = requests.get(f"{base_url}/api/1/item/{created_item['id']}")
            r2 = requests.get(f"{base_url}/api/1/item/{created_item['id']}")

        with allure.step("Проверяем что ответы одинаковые"):
            assert r1.json() == r2.json()


@allure.feature("Получение объявления по id")
@allure.story("Негативные сценарии")
class TestGetItemNegative:
    """TC-021 - TC-023 — негативные сценарии"""

    @allure.title("TC-021: Несуществующий id")
    def test_get_item_not_found(self, base_url):
        with allure.step("GET с несуществующим id"):
            response = requests.get(
                f"{base_url}/api/1/item/00000000-0000-0000-0000-000000000000"
            )

        with allure.step("Проверяем статус 404"):
            assert response.status_code == HTTPStatus.NOT_FOUND

    @allure.title("TC-022: Невалидный формат id")
    def test_get_item_invalid_id_format(self, base_url):
        with allure.step("GET с невалидным id 'not-a-valid-uuid'"):
            response = requests.get(f"{base_url}/api/1/item/not-a-valid-uuid")

        with allure.step("Проверяем статус 400 или 404"):
            assert response.status_code in (
                HTTPStatus.BAD_REQUEST,
                HTTPStatus.NOT_FOUND,
            )

    @allure.title("TC-023: Числовой id (не UUID)")
    def test_get_item_numeric_id(self, base_url):
        with allure.step("GET с числовым id '12345'"):
            response = requests.get(f"{base_url}/api/1/item/12345")

        with allure.step("Проверяем статус 400 или 404"):
            assert response.status_code in (
                HTTPStatus.BAD_REQUEST,
                HTTPStatus.NOT_FOUND,
            )
