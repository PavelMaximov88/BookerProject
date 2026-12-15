from datetime import datetime, timedelta

import pytest
from faker import Faker

from core.clients.api_client import APIClient

@pytest.fixture(scope="session")
def api_client():
    """Авторизованный клиент. Создаётся один раз, раздаётся всем тестам."""
    client = APIClient()        # создать объект
    client.auth()               # авторизоваться — токен в сессии
    return client               # тест получит готовый клиент

@pytest.fixture
def booking_dates():
    """Даты: заезд через 10 дней, выезд через 5 дней после заезда."""
    today = datetime.today()
    checkin_date = today + timedelta(days=10)
    checkout_date = checkin_date + timedelta(days=5)

    return {
        "checkin": checkin_date.strftime("%Y-%m-%d"),     # "2026-12-22"
        "checkout": checkout_date.strftime("%Y-%m-%d"),   # "2026-12-27"
    }

@pytest.fixture
def generate_random_booking_data(booking_dates):
    """Полное тело брони. Зависит от booking_dates — pytest сам подставит."""
    faker = Faker("ru_RU")                                # ОДИН объект

    if faker.boolean():
        firstname = faker.first_name_male()
        lastname = faker.last_name_male()
    else:
        firstname = faker.first_name_female()
        lastname = faker.last_name_female()

    return {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": faker.random_int(min=100, max=999),  # 3-значная цена
        "depositpaid": faker.boolean(),
        "bookingdates": booking_dates,                 # ← из другой фикстуры
        "additionalneeds": faker.random_element(
            ["Завтрак", "Обед", "Ужин"]
        ),
    }

@pytest.fixture
def booking_dates_past():
    today = datetime.today()
    checkin_date = today - timedelta(days=30)
    checkout_date = today - timedelta(days=25)
    return {
        "checkin": checkin_date.strftime("%Y-%m-%d"),
        "checkout": checkout_date.strftime("%Y-%m-%d"),
    }

@pytest.fixture
def created_booking(api_client, generate_random_booking_data):
    """Создаёт бронь через API, удаляет после теста (даже при падении assert)."""
    data = generate_random_booking_data
    created = api_client.create_booking(data)

    yield created                                  # ← отдать тесту

    # teardown — выполнится ВСЕГДА (pytest гарантирует)
    try:
        api_client.delete_booking(created["bookingid"])
    except Exception:
        pass               