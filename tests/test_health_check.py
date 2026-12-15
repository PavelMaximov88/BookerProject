import allure
import pytest
import requests


# 1. ЖИВОЙ стенд — позитив
@allure.feature("Test Ping")
@allure.story("Test connection")
def test_ping(api_client):
    status_code = api_client.ping()
    assert status_code == 201, f"Expected status 201 but got {status_code}"

# 2. Сервер недоступен — Exception
@allure.feature("Test Ping")
@allure.story("Test server unavailability")
def test_ping_server_unavailable(api_client, mocker):
    mocker.patch.object(
        api_client.session,
        "get",
        side_effect=Exception("Server unavailable"),
    )
    with pytest.raises(Exception, match="Server unavailable"):
        api_client.ping()

# 3. Код 405 — не тот метод
@allure.feature("Test Ping")
@allure.story("Test wrong HTTP method")
def test_ping_wrong_method(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 405
    mocker.patch.object(
        api_client.session,
        "get",
        return_value=mock_response
    )

    with pytest.raises(AssertionError, match="Expected status 201 but got 405"):
        api_client.ping()

# 4. Реальный HTTPError — 503 через requests.Response
@allure.feature("Test Ping")
@allure.story("Test real HTTP error")
def test_ping_real_http_error(api_client, mocker):
    fake_response = requests.Response()
    fake_response.status_code = 503
    fake_response.url = "https://restful-booker.herokuapp.com/ping"
    mocker.patch.object(
        api_client.session,
        "get",
        return_value=fake_response
    )

    with pytest.raises(requests.HTTPError, match="503"):
        api_client.ping()

# 5. Код 500 — внутренняя ошибка сервера
@allure.feature("Test Ping")
@allure.story("Test server error")
def test_ping_internal_server_error(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 500
    mocker.patch.object(
        api_client.session,
        "get",
        return_value=mock_response
    )

    with pytest.raises(AssertionError, match="Expected status 201 but got 500"):
        api_client.ping()

# 6. Код 404 — не тот URL
@allure.feature("Test Ping")
@allure.story("Test wrong URL")
def test_ping_not_found(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 404
    mocker.patch.object(
        api_client.session,
        "get",
        return_value=mock_response
    )

    with pytest.raises(AssertionError, match="Expected status 201 but got 404"):
        api_client.ping()

# 7. Код 200 — не тот успешный код (ждём 201)
@allure.feature("Test Ping")
@allure.story("Test connection with different success code")
def test_ping_success_different_code(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mocker.patch.object(
        api_client.session,
        "get",
        return_value=mock_response
    )
    with pytest.raises(AssertionError, match="Expected status 201 but got 200"):
        api_client.ping()

# 8. Timeout
@allure.feature("Test Ping")
@allure.story("Test timeout")
def test_ping_timeout(api_client, mocker):
    mocker.patch.object(
        api_client.session,
        "get",
        side_effect=requests.Timeout,
    )
    with pytest.raises(requests.Timeout):
        api_client.ping()

# 9. ConnectionError 
@allure.feature("Test Ping")
@allure.story("Test connection error")
def test_ping_connection_error(api_client, mocker):
    mocker.patch.object(
        api_client.session,
        "get",
        side_effect=requests.ConnectionError("No connection"),
    )
    with pytest.raises(requests.ConnectionError, match="No connection"):
        api_client.ping()



