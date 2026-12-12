import os
import shutil
import time
from pathlib import Path
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse

LOCAL = "http://127.0.0.1:7000"


def _wait_ready(process):
    deadline = time.monotonic() + 25
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java exited with code {process.returncode}")
        try:
            response = requests.post(
                LOCAL + "/login",
                json={"login": uuid4().hex, "password": uuid4().hex},
                timeout=1,
            )
            if (
                response.ok
                and OperationResponse.from_string(response.text).code
                == OperationResponse.NO_USER_INCORRECT_PASSWORD
            ):
                return
        except (requests.ConnectionError, requests.Timeout):
            time.sleep(0.1)
            continue
        time.sleep(0.1)
    raise RuntimeError("The login endpoint did not become ready")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return
        java = shutil.which("java")
        if not java:
            pytest.fail("Java 21 is required")
        jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
        with Popen(
            [java, "-jar", str(jar)],
            cwd=tmp_path_factory.mktemp("accounts"),
            stdin=PIPE,
            text=True,
        ) as process:
            try:
                _wait_ready(process)
                yield
            finally:
                try:
                    process.communicate("stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.wait()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", LOCAL), None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex[:16]
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.get_balance(account) == 0.0
        assert self.client.logout(account) is True

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex[:16]
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.get_balance(account) == 0.0
        assert self.client.logout(account) is True

    def test_balance_across_transactions(self):
        account = self.client.register(uuid4().hex, uuid4().hex)
        try:
            assert self.client.get_balance(account) == 0.0
            assert self.client.deposit(account, 125.5) == 125.5
            assert self.client.withdraw(account, 25.5) == 100.0
            with pytest.raises(OperationException) as error:
                self.client.withdraw(account, 101.0)
            assert error.value.response.code == OperationResponse.NO_MONEY
            assert self.client.get_balance(account) == 100.0
        finally:
            self.client.logout(account)
