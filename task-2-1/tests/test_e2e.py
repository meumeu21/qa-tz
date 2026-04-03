from http import HTTPStatus

import allure
import requests


# E2E — сценарии, объединяющие несколько эндпоинтов

@allure.feature("E2E")
class TestE2E:

    @allure.title("TC-E01: Создать - Получить по id")
    def test_create_then_get_by_id(self, base_url, item_payload):
        with allure.step("Создаём объявление"):
            create_response = requests.post(f"{base_url}/api/1/item", json=item_payload)
            assert create_response.status_code == HTTPStatus.OK
            item_id = create_response.json()["status"].split(" - ")[1]

        with allure.step(f"Получаем объявление по id={item_id}"):
            get_response = requests.get(f"{base_url}/api/1/item/{item_id}")
            assert get_response.status_code == HTTPStatus.OK
            item = get_response.json()[0]

        with allure.step("Проверяем что данные совпадают"):
            assert item["id"] == item_id
            assert item["name"] == item_payload["name"]
            assert item["price"] == item_payload["price"]
            assert item["sellerId"] == item_payload["sellerID"]

    @allure.title("TC-E02: Создать - Список продавца содержит объявление")
    def test_create_then_appears_in_seller_list(self, base_url, item_payload):
        with allure.step("Создаём объявление"):
            create_response = requests.post(f"{base_url}/api/1/item", json=item_payload)
            assert create_response.status_code == HTTPStatus.OK
            item_id = create_response.json()["status"].split(" - ")[1]
            seller_id = item_payload["sellerID"]

        with allure.step(f"Получаем список объявлений продавца {seller_id}"):
            list_response = requests.get(f"{base_url}/api/1/{seller_id}/item")
            assert list_response.status_code == HTTPStatus.OK

        with allure.step("Проверяем что созданное объявление есть в списке"):
            ids_in_list = [item["id"] for item in list_response.json()]
            assert (
                item_id in ids_in_list
            ), f"Объявление {item_id} не найдено в списке продавца"

    @allure.title("TC-E03: Создать несколько - все в списке продавца")
    def test_create_multiple_all_in_seller_list(self, base_url, unique_seller_id):
        created_ids = []

        with allure.step("Создаём 3 объявления для одного продавца"):
            for i in range(3):
                payload = {
                    "sellerID": unique_seller_id,
                    "name": f"Item {i + 1}",
                    "price": (i + 1) * 100,
                    "statistics": {
                        "likes": i + 1,
                        "viewCount": (i + 1) * 10,
                        "contacts": i + 1,
                    },
                }
                response = requests.post(f"{base_url}/api/1/item", json=payload)
                assert response.status_code == HTTPStatus.OK
                created_ids.append(response.json()["status"].split(" - ")[1])

        with allure.step(f"Получаем список объявлений продавца {unique_seller_id}"):
            list_response = requests.get(f"{base_url}/api/1/{unique_seller_id}/item")
            assert list_response.status_code == HTTPStatus.OK

        with allure.step("Проверяем что все 3 объявления есть в списке"):
            ids_in_list = [item["id"] for item in list_response.json()]
            for item_id in created_ids:
                assert (
                    item_id in ids_in_list
                ), f"Объявление {item_id} не найдено в списке"

    @allure.title("TC-E04: Создать - Получить статистику")
    def test_create_then_get_statistic(self, base_url, item_payload):
        with allure.step("Создаём объявление"):
            create_response = requests.post(f"{base_url}/api/1/item", json=item_payload)
            assert create_response.status_code == HTTPStatus.OK
            item_id = create_response.json()["status"].split(" - ")[1]

        with allure.step(f"Получаем статистику по id={item_id}"):
            stat_response = requests.get(f"{base_url}/api/1/statistic/{item_id}")
            assert stat_response.status_code == HTTPStatus.OK
            statistic = stat_response.json()[0]

        with allure.step("Сравниваем статистику с payload"):
            expected = item_payload["statistics"]
            assert statistic["likes"] == expected["likes"]
            assert statistic["viewCount"] == expected["viewCount"]
            assert statistic["contacts"] == expected["contacts"]

    @allure.title("TC-E05: Данные консистентны между эндпоинтами")
    def test_data_consistent_across_endpoints(self, base_url, item_payload):
        with allure.step("Создаём объявление"):
            create_response = requests.post(f"{base_url}/api/1/item", json=item_payload)
            assert create_response.status_code == HTTPStatus.OK
            item_id = create_response.json()["status"].split(" - ")[1]
            seller_id = item_payload["sellerID"]

        with allure.step("Получаем объявление по id"):
            by_id = requests.get(f"{base_url}/api/1/item/{item_id}").json()[0]

        with allure.step("Получаем объявление из списка продавца"):
            seller_list = requests.get(f"{base_url}/api/1/{seller_id}/item").json()
            by_seller = next(item for item in seller_list if item["id"] == item_id)

        with allure.step("Сравниваем данные из двух эндпоинтов"):
            assert by_id["name"] == by_seller["name"]
            assert by_id["price"] == by_seller["price"]
            assert by_id["sellerId"] == by_seller["sellerId"]
