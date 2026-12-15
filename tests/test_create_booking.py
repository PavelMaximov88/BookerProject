import allure



@allure.feature("Create Booking")
@allure.story("Create booking with random data")
def test_create_booking(api_client, created_booking, generate_random_booking_data):
    data = generate_random_booking_data

    assert created_booking["bookingid"] > 0, "bookingid должен быть положительным"

    for field in ("firstname", "lastname", "totalprice", "depositpaid",
                  "bookingdates", "additionalneeds"):
        assert created_booking["booking"][field] == data[field], (
            f"Поле {field!r}: ждали {data[field]!r}, "
            f"пришло {created_booking['booking'].get(field)!r}"
        )
        