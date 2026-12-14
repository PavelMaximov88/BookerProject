import allure


@allure.feature("Create Booking")
@allure.story("Create booking with random data")
def test_create_booking(api_client, generate_random_booking_data):
    data = generate_random_booking_data

    created = None
    try:
        created = api_client.create_booking(data)

        assert created["bookingid"] > 0, "bookingid должен быть положительным"

        for field in ("firstname", "lastname", "totalprice", "depositpaid",
                      "bookingdates", "additionalneeds"):
            assert created["booking"][field] == data[field], (
                f"Поле {field!r}: ждали {data[field]!r}, "
                f"пришло {created['booking'].get(field)!r}"
            )
    finally:
        if created is not None:
            try:
                api_client.delete_booking(created["bookingid"])
            except Exception:
                pass