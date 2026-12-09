"""API-клиент restful-booker: сессия, endpoints, ping, auth."""
import os

import allure
import requests
from dotenv import load_dotenv

from core.clients.endpoints import Endpoints
from core.settings.config import Timeouts, Users
from core.settings.environments import Environment

load_dotenv()

class APIClient:
    def __init__(self):
        environment_str = os.getenv("ENVIRONMENT")
        try:
            environment = Environment[environment_str]
        except KeyError:
            raise ValueError(f"Unsupported environment value: {environment_str}")

        self.base_url = self.get_base_url(environment)

        # Одна сессия на весь клиент — общие соединения и заголовки
        self.session = requests.Session()
        # ДОБАВЛЯЕМ заголовок к стандартным, НЕ перезаписываем
        self.session.headers.update({"Content-Type": "application/json"})

    def get_base_url(self, environment: Environment):
        if environment == Environment.TEST:
            return os.getenv("TEST_BASE_URL")
        elif environment == Environment.PROD:
            return os.getenv("PROD_BASE_URL")
        else:
            raise ValueError(f"Unsupported environment: {environment}")

    def ping(self):
        """GET /ping — health check. Стенд отвечает 201 Created."""
        with allure.step("Ping api client"):
            url = f"{self.base_url}/{Endpoints.PING_ENDPOINT.value}"
            response = self.session.get(url)
            response.raise_for_status()

        with allure.step("Checking status code"):
            assert response.status_code == 201, (
                f"Expected status 201 but got {response.status_code}"
            )
        return response.status_code

    def auth(self):
        """POST /auth — получить токен, положить в заголовки сессии."""
        with allure.step("Getting authenticate"):
            url = f"{self.base_url}/{Endpoints.AUTH_ENDPOINT.value}"
            payload = {
                "username": Users.USERNAME.value,
                "password": Users.PASSWORD.value,
            }
            response = self.session.post(
                url,
                json=payload,
                timeout=Timeouts.TIMEOUT.value
            )
            response.raise_for_status()

        with allure.step("Checking status code"):
            assert response.status_code == 200, (
                    f"Expected status 200 but got {response.status_code}"
            )

        token = response.json().get("token")
        assert token, f"Token not received, response: {response.json()}"

        with allure.step("Updating header with authorization"):
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get_booking_by_id(self, booking_id):
        """GET /booking/{id} — получить бронь по id. Успех: 200 + JSON."""
        with allure.step(f"Getting booking by id: {booking_id}"):
            url = f"{self.base_url}/{Endpoints.BOOKING_ENDPOINT.value}/{booking_id}"
            response = self.session.get(url, timeout=Timeouts.TIMEOUT.value)
            response.raise_for_status()

        with allure.step("Checking status code"):
            assert response.status_code == 200, (
                f"Expected status 200 but got {response.status_code}"
            )
        return response.json()



