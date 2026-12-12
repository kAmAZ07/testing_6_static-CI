from unittest import mock

import pytest

from ru.hse.OperationException import OperationException
from ru.hse.Account import Account
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.Client import Client
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.IAccountDataSource import IAccountDataSource


class TestServerlessClientIntegrationAuth:
    def setup_method(self):
        self.data_source = mock.create_autospec(IAccountDataSource)
        self.auth_source = mock.create_autospec(IAuthorizationSource)

    def test_client_login_correct_success(self):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )

        client = Client(self.auth_source, self.data_source)

        account = client.login(correct_login, correct_password)

        assert account is not None
        assert account.active_session == session_id

    @pytest.mark.parametrize(
        "exception_code",
        [
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.NO_USER_INCORRECT_PASSWORD,
            OperationResponse.ALREADY_LOGGED,
        ],
    )
    def test_client_login_exceptions(self, exception_code):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            exception_code, session_id
        )

        client = Client(self.auth_source, self.data_source)

        with pytest.raises(OperationException) as excinfo:
            client.login(correct_login, correct_password)

        assert excinfo.value.response.code == exception_code

    def test_client_logout_login_correct_success(self):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.SUCCEED, None
        )
        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )

        client = Client(self.auth_source, self.data_source)
        a = client.login(correct_login, correct_password)
        client.logout(a)

        a = client.login(correct_login, correct_password)

        assert a is not None

    def test_client_login_login_already_logged(self):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )

        client = Client(self.auth_source, self.data_source)
        client.login(correct_login, correct_password)

        with pytest.raises(OperationException) as excinfo:
            client.login(correct_login, correct_password)

        exc = excinfo.value
        assert exc.response.code == OperationResponse.ALREADY_LOGGED

    def test_client_logout_not_logged_remote(self):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.NOT_LOGGED, None
        )

        client = Client(self.auth_source, self.data_source)
        a = client.login(correct_login, correct_password)

        with pytest.raises(OperationException) as excinfo:
            client.logout(a)

        exc = excinfo.value

        assert exc is not None
        assert exc.response is not None
        assert exc.response.code == OperationResponse.NOT_LOGGED

    def test_client_logout_not_logged_local(self):
        correct_login = "someLogin"
        session_id = 1
        client = Client(self.auth_source, self.data_source)
        a = Account(correct_login)
        a.active_session = session_id
        a.init_data_storage(self.data_source)

        with pytest.raises(OperationException) as exc_info:
            client.logout(a)

        exc = exc_info.value
        assert exc is not None
        assert exc.response is not None
        assert exc.response.code == OperationResponse.NOT_LOGGED

    def test_client_logout_logged_success(self):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.SUCCEED, None
        )

        client = Client(self.auth_source, self.data_source)
        a = client.login(correct_login, correct_password)

        result = client.logout(a)

        assert result is True

    @pytest.mark.parametrize(
        "exception_code",
        [
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ],
    )
    def test_client_logout_exceptions(self, exception_code):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(exception_code, None)

        client = Client(self.auth_source, self.data_source)
        a = client.login(correct_login, correct_password)

        with pytest.raises(OperationException) as exc_info:
            client.logout(a)

        exc = exc_info.value
        assert exc.response is not None
        assert exc.response.code == exception_code

    def test_client_double_logout_logged_success(self):
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.SUCCEED, None
        )

        client = Client(self.auth_source, self.data_source)
        account = client.login(correct_login, correct_password)
        client.logout(account)

        with pytest.raises(OperationException) as exc_info:
            client.logout(account)

        exc = exc_info.value

        assert exc is not None
        assert exc.response is not None
        assert exc.response.code == OperationResponse.NOT_LOGGED
