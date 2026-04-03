from http import HTTPStatus

import allure
import requests


# GET /api/1/statistic/:id — Получение статистики по объявлению

@allure.feature("Статистика объявления")
@allure.story("Позитивные сценарии")
class TestGetStatisticPositive:
    """TC-030 - TC-032 — позитивные сценарии"""

    @allure.title("TC-030: Получение статистики существующего объявления")
    def test_get_statistic_returns_200(self, base_url, created_item):
        with allure.step(f"GET /api/1/statistic/{created_item['id']}"):
            response = requests.get(f"{base_url}/api/1/statistic/{created_item['id']}")

        with allure.step("Проверяем статус 200"):
            assert response.status_code == HTTPStatus.OK

    @allure.title("TC-031: Ответ содержит все поля статистики")
    def test_get_statistic_has_all_fields(self, base_url, created_item):
        with allure.step("GET /api/1/statistic/:id"):
            response = requests.get(f"{base_url}/api/1/statistic/{created_item['id']}")
            statistic = response.json()[0]

        with allure.step("Проверяем наличие полей likes, viewCount, contacts"):
            assert response.status_code == HTTPStatus.OK
            for field in ["likes", "viewCount", "contacts"]:
                assert field in statistic, f"Отсутствует поле '{field}'"

    @allure.title("TC-032: Поля статистики — целые числа")
    def test_get_statistic_fields_are_integers(self, base_url, created_item):
        with allure.step("GET /api/1/statistic/:id"):
            response = requests.get(f"{base_url}/api/1/statistic/{created_item['id']}")
            statistic = response.json()[0]

        with allure.step("Проверяем типы полей"):
            assert response.status_code == HTTPStatus.OK
            assert isinstance(statistic["likes"], int), "likes должен быть int"
            assert isinstance(statistic["viewCount"], int), "viewCount должен быть int"
            assert isinstance(statistic["contacts"], int), "contacts должен быть int"


@allure.feature("Статистика объявления")
@allure.story("Негативные сценарии")
class TestGetStatisticNegative:
    """TC-033 - TC-034 — негативные сценарии"""

    @allure.title("TC-033: Статистика по несуществующему id")
    def test_get_statistic_not_found(self, base_url):
        with allure.step("GET /api/1/statistic/00000000-0000-0000-0000-000000000000"):
            response = requests.get(
                f"{base_url}/api/1/statistic/00000000-0000-0000-0000-000000000000"
            )

        with allure.step("Проверяем статус 404"):
            assert response.status_code == HTTPStatus.NOT_FOUND

    @allure.title("TC-034: Невалидный id")
    def test_get_statistic_invalid_id(self, base_url):
        with allure.step("GET /api/1/statistic/not-a-uuid"):
            response = requests.get(f"{base_url}/api/1/statistic/not-a-uuid")

        with allure.step("Проверяем статус 400 или 404"):
            assert response.status_code in (
                HTTPStatus.BAD_REQUEST,
                HTTPStatus.NOT_FOUND,
            )
