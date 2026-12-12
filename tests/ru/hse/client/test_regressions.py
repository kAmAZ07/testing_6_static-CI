from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.Account import Account
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


@pytest.mark.parametrize("value", [None, "текст|с разделителем", 0, 2**40, 1.25])
def test_response_round_trip(value):
    encoded = OperationException(R(4, R(0, value))).to_result_string()
    response = R.from_string(encoded)
    assert response.code == R.INCORRECT_RESPONSE
    assert response.body.code == R.SUCCEED
    assert response.body.body == value
    assert str(response.body) == ("SUCCEED" if value is None else f"SUCCEED[{value}]")


@pytest.mark.parametrize("invalid", ["-1", "abc", "0|1", "0|8|x", "0|2|!"])
def test_malformed_response(invalid):
    response = R.from_string(invalid)
    assert response.code == R.UNDEFINED_ERROR
    assert response.body == invalid


def test_session_zero_and_logout():
    auth, storage = Mock(), Mock()
    auth.register.return_value = R(0, 0)
    auth.logout.return_value = R.SUCCEED_RESPONSE
    storage.get_balance.return_value = R(0, 12.5)
    client = Client(auth, storage)
    account = client.register("login", "sample")
    auth.register.assert_called_once_with("login", "encoded_sample")
    assert client.get_balance(account) == 12.5
    storage.get_balance.assert_called_once_with("login", 0)
    assert client.logout(account)
    auth.logout.assert_called_once_with("login", 0)
    with pytest.raises(OperationException) as error:
        client.get_balance(account)
    assert error.value.response.code == R.NOT_LOGGED
    storage.get_balance.assert_called_once()


def test_remote_duplicate_registration():
    auth = Mock()
    auth.register.return_value = R.ALREADY_INITIATED_RESPONSE
    with pytest.raises(OperationException) as error:
        Client(auth, Mock()).register("login", "sample")
    assert error.value.response.code == R.ALREADY_INITIATED


def test_malformed_login_not_cached():
    auth = Mock()
    auth.login.return_value = R(0, True)
    client = Client(auth, Mock())
    assert client.login("user", "sample") is None
    manager = client.get_account_manager()
    assert manager.active_accounts == {}
    assert manager.get_exceptions()[0].response.code == R.INCORRECT_RESPONSE


def test_invalid_deposit_session():
    account = Account("login")
    account.active_session = 10
    storage = Mock()
    storage.deposit.return_value = R.INCORRECT_SESSION_RESPONSE
    account.init_data_storage(storage)
    with pytest.raises(OperationException) as error:
        Client.deposit(account, 1.5)
    assert error.value.response.code == R.INCORRECT_SESSION


@patch("requests.post")
def test_http_withdraw(post):
    post.return_value.text = R(0, 5.0).to_result_string()
    response = ApiClient("https://example.test/").withdraw("a", 0, 3.0)
    assert response.body == 5.0
    post.assert_called_once_with(
        "https://example.test/account/withdraw",
        json={"login": "a", "session": 0, "amount": 3.0},
        timeout=(3.05, 10),
    )


@pytest.mark.parametrize(
    "exception,code",
    [
        (requests.Timeout, R.CONNECTION_ERROR),
        (requests.ConnectionError, R.CONNECTION_ERROR),
        (requests.HTTPError, R.UNDEFINED_ERROR),
    ],
)
def test_http_error(exception, code):
    with patch("requests.post", side_effect=exception):
        assert ApiClient("https://example.test").get_balance("a", 1).code == code


@patch("socket.create_connection")
def test_ping_retries(connect):
    connect.side_effect = [OSError(), OSError()]
    assert not ApiClient("http://localhost:7000").ping("localhost", 1)
    assert connect.call_count == 2
    connect.assert_called_with(("localhost", 7000), timeout=3)
