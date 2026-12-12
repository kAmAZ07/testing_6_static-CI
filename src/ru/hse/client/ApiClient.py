import socket
from urllib.parse import urlsplit

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse as Response


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url.rstrip("/")

    def _post(self, path: str, **payload: str | int | float) -> Response:
        try:
            response = requests.post(
                self.connection_uri + path, json=payload, timeout=(3.05, 10)
            )
            response.raise_for_status()
            return Response.from_string(response.text)
        except (requests.ConnectionError, requests.Timeout) as exc:
            return Response(Response.CONNECTION_ERROR, str(exc))
        except requests.RequestException as exc:
            return Response(Response.UNDEFINED_ERROR, str(exc))

    def withdraw(self, login: str, session: int, balance: float) -> Response:
        return self._post(
            "/account/withdraw", login=login, session=session, amount=balance
        )

    def deposit(self, login: str, session: int, balance: float) -> Response:
        return self._post(
            "/account/deposit", login=login, session=session, amount=balance
        )

    def get_balance(self, login: str, session: int) -> Response:
        return self._post("/account/balance", login=login, session=session)

    def register(self, login: str, password: str) -> Response:
        return self._post("/register", login=login, password=password)

    def login(self, login: str, password: str) -> Response:
        return self._post("/login", login=login, password=password)

    def logout(self, login: str, active_session: int) -> Response:
        return self._post("/account/logout", login=login, session=active_session)

    def ping(self, host: str, retry_count: int) -> bool:
        """Check the API's TCP port once plus the requested retries."""
        uri = urlsplit(self.connection_uri)
        port = uri.port or (443 if uri.scheme == "https" else 80)
        for _ in range(1 + max(0, retry_count)):
            try:
                with socket.create_connection((host, port), timeout=3):
                    return True
            except OSError:
                continue
        return False
