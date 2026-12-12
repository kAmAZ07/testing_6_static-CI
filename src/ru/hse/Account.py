from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse as Response


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data

    @staticmethod
    def _validate(response: Response, *, withdrawal: bool = False) -> Response:
        errors = {
            Response.CONNECTION_ERROR: Response.CONNECTION_ERROR_RESPONSE,
            Response.NOT_LOGGED: Response.NOT_LOGGED_RESPONSE,
            Response.INCORRECT_SESSION: Response.INCORRECT_SESSION_RESPONSE,
        }
        if response.code in errors:
            return errors[response.code]
        if response.code == Response.UNDEFINED_ERROR:
            return response
        valid = response.code == Response.SUCCEED or (
            withdrawal and response.code == Response.NO_MONEY
        )
        if valid and isinstance(response.body, float):
            return Response(response.code, response.body)
        return Response(Response.INCORRECT_RESPONSE, response)

    def withdraw(self, amount: float) -> Response:
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE
        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._validate(response, withdrawal=True)

    def deposit(self, amount: float) -> Response:
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE
        return self._validate(
            self.storage.deposit(self.login, self.active_session, amount)
        )

    def get_balance(self) -> Response:
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE
        return self._validate(self.storage.get_balance(self.login, self.active_session))
