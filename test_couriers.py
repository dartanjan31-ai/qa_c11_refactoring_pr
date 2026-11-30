import os

import pytest
from dotenv import load_dotenv

from api_client import CourierAPIClient

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:5001/api")
AUTH_TOKEN = os.getenv("AUTH_TOKEN", "test_token_123")


@pytest.fixture
def client():
    return CourierAPIClient(BASE_URL, AUTH_TOKEN)


class TestCourierHelpers:

    def test_get_courier_by_id(self, client):
        # Создаём курьера, чтобы не зависеть от данных сервера
        created = client.create_courier({
            "first_name": "Get",
            "last_name": "Me",
            "phone": "+79999999999",
        })
        courier_id = created["id"]
        courier = client.get_courier_by_id(courier_id)
        assert courier is not None

    def test_create_courier(self, client):
        data = {
            "first_name": "Test",
            "last_name": "Courier",
            "phone": "+79999999999",
        }
        result = client.create_courier(data)
        assert result is not None

    def test_get_nonexistent_courier_raises(self, client):
        with pytest.raises(Exception):
            client.get_courier_by_id(99999)

    def test_delete_courier(self, client):
        # Создаём нового курьера, чтобы не удалять данные, нужные другим тестам
        create_data = {
            "first_name": "Delete",
            "last_name": "Me",
            "phone": "+79999999999",
        }
        created = client.create_courier(create_data)
        courier_id = created["id"]

        result = client.delete_courier(courier_id)
        assert result is not None

        # Проверяем, что курьер действительно удалён
        with pytest.raises(Exception):
            client.get_courier_by_id(courier_id)