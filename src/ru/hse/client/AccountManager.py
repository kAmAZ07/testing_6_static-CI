from collections import deque
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response


class AccountManager:
    def __init__(
        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
    ):
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.server_auth_data: IAuthorizationSource
        self.server_accounts_data: IAccountDataSource
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def init(
        self, auth_source: IAuthorizationSource, data_source: IAccountDataSource
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException(Response.ALREADY_INITIATED_RESPONSE)
        if auth_source is None or data_source is None:
            raise OperationException(Response.NULL_ARGUMENT_EXCEPTION)
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(self, login: str, password: str) -> Account | None:
        return self._authenticate(login, password, register=True)

    def login(self, login: str, password: str) -> Account | None:
        return self._authenticate(login, password, register=False)

    def _authenticate(
        self, login: str, password: str, *, register: bool
    ) -> Account | None:
        hashed = self.get_encoded_password(password)
        if not login or not hashed:
            self.register_exception(
                OperationException(Response.NULL_ARGUMENT_EXCEPTION)
            )
            return None

        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active:
                error = (
                    Response.ALREADY_INITIATED_RESPONSE
                    if register
                    else Response(Response.ALREADY_LOGGED, active.active_session)
                )
                self.register_exception(OperationException(error))
                return None

            call = self.call_register if register else self.call_login
            response = call(login, hashed)
            if response.code != Response.SUCCEED:
                self.register_exception(OperationException(response))
                return None
            account = response.body
            self.active_accounts[login] = account
            return account

    def _account_response(
        self, login: str, response: Response, errors: set[int]
    ) -> Response:
        if response.code in errors:
            return response
        if response.code != Response.SUCCEED or type(response.body) is not int:
            return Response(Response.INCORRECT_RESPONSE, response)
        account = Account(login)
        account.active_session = response.body
        account.init_data_storage(self.server_accounts_data)
        return Response(Response.SUCCEED, account)

    def call_register(self, login: str, password: str) -> Response:
        response = self.server_auth_data.register(login, password)
        return self._account_response(
            login,
            response,
            {
                Response.CONNECTION_ERROR,
                Response.UNDEFINED_ERROR,
                Response.ALREADY_INITIATED,
            },
        )

    def call_login(self, login: str, password: str) -> Response:
        response = self.server_auth_data.login(login, password)
        return self._account_response(
            login,
            response,
            {
                Response.CONNECTION_ERROR,
                Response.UNDEFINED_ERROR,
                Response.NO_USER_INCORRECT_PASSWORD,
                Response.ALREADY_LOGGED,
            },
        )

    def call_logout(self, account: Account) -> Response:
        session = account.get_active_session()
        if session is None:
            return Response.NOT_LOGGED_RESPONSE
        response = self.server_auth_data.logout(account.get_login(), session)
        if response.code in {
            Response.SUCCEED,
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
            Response.NOT_LOGGED,
            Response.INCORRECT_SESSION,
        }:
            return response
        return Response(Response.INCORRECT_RESPONSE, response)

    def logout(self, account: Account) -> bool:
        if not account or not account.get_login():
            self.register_exception(
                OperationException(Response.NULL_ARGUMENT_EXCEPTION)
            )
            return False
        with self.accounts_lock:
            login = account.get_login()
            active = self.active_accounts.get(login)
            if not active:
                self.register_exception(
                    OperationException(Response.NOT_LOGGED_RESPONSE)
                )
                return False
            if active.active_session != account.active_session:
                self.register_exception(
                    OperationException(Response.INCORRECT_SESSION_RESPONSE)
                )
                return False
            response = self.call_logout(active)
            if response.code != Response.SUCCEED:
                self.register_exception(OperationException(response))
                return False
            del self.active_accounts[login]
            active.active_session = None
            return True

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
