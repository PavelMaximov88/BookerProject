import allure
import pytest
import requests
from pydantic import ValidationError

from core.models.booking import BookingResponse

@allure.feature("Test creating booking")
@allure.story("Positive: creating booking with custom data")
def test_create_booking_with_custom_data(api_client):
    booking_data = {
        "firstname": "Ivan",
        "lastname": "Ivanovich",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-02-01",
            "checkout": "2025-02-10",
        },
        "additionalneeds": "Dinner",
    }

    response = api_client.create_booking(booking_data)

    try:
        booking_response = BookingResponse.model_validate(response)
    except ValidationError as e:
        pytest.fail(f"Response validation failed: {e}")

    assert booking_response.bookingid > 0, "bookingid должен быть положительным"
    assert booking_response.booking.firstname == booking_data["firstname"], "firstname не совпал"
    assert booking_response.booking.lastname == booking_data["lastname"], "lastname не совпал"
    assert booking_response.booking.totalprice == booking_data["totalprice"], "totalprice не совпал"
    assert booking_response.booking.depositpaid == booking_data["depositpaid"], "depositpaid не совпал"
    assert str(booking_response.booking.bookingdates.checkin) == booking_data["bookingdates"][
        "checkin"], "checkin не совпал"
    assert str(booking_response.booking.bookingdates.checkout) == booking_data["bookingdates"][
        "checkout"], "checkout не совпал"
    assert booking_response.booking.additionalneeds == booking_data["additionalneeds"], "additionalneeds не совпал"

    api_client.delete_booking(booking_response.bookingid)


@allure.feature("Test creating booking")
@allure.story("Positive: creating booking with random data")
def test_create_booking_with_random_data(api_client, generate_random_booking_data):
    booking_data = generate_random_booking_data
    response = api_client.create_booking(booking_data)

    try:
        booking_response = BookingResponse.model_validate(response)
    except ValidationError as e:
        pytest.fail(f"Response validation failed: {e}")

    assert booking_response.bookingid > 0
    assert booking_response.booking.firstname == booking_data["firstname"],"bookingid должен быть положительным"
    assert booking_response.booking.lastname == booking_data["lastname"],"firstname не совпал"
    assert booking_response.booking.totalprice == booking_data["totalprice"]
    assert booking_response.booking.depositpaid == booking_data["depositpaid"]
    assert str(booking_response.booking.bookingdates.checkin) == booking_data["bookingdates"]["checkin"]
    assert str(booking_response.booking.bookingdates.checkout) == booking_data["bookingdates"]["checkout"]
    assert booking_response.booking.additionalneeds == booking_data["additionalneeds"]

    api_client.delete_booking(booking_response.bookingid)


@allure.feature("Test creating booking")
@allure.story("Negative: creating booking without firstname")
def test_create_booking_without_firstname(api_client):
    booking_data = {
        "lastname": "Ivanovich",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2025-02-01", "checkout": "2025-02-10"},
        "additionalneeds": "Dinner",
    }

    with pytest.raises(requests.HTTPError):
        api_client.create_booking(booking_data)

@allure.feature("Test creating booking")
@allure.story("Negative: creating booking with invalid totalprice type")
def test_create_booking_with_invalid_totalprice(api_client):
    booking_data = {
        "firstname": "Ivan",
        "lastname": "Ivanovich",
        "totalprice": "abc",
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-02-01",
            "checkout": "2025-02-10",
        },
        "additionalneeds": "Dinner",
    }

    response = api_client.create_booking(booking_data)

    try:
        with pytest.raises(ValidationError) as exc_info:
            BookingResponse.model_validate(response)

        assert "totalprice" in str(exc_info.value), (
            f"Ожидалась ошибка на totalprice, пришло: {exc_info.value}"
        )
    finally:
        api_client.delete_booking(response["bookingid"])