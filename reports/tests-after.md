# Результаты проверок

Python 3.12.9 · Windows · локальный запуск

## Vulture tests · код 3

`vulture tests`

````text
tests\ru\hse\client\test_regressions.py:104: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerClientSystem.py:43: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:326: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:596: unused attribute 'side_effect' (60% confidence)
````

## Bandit tests · код 1

`bandit -r tests`

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.9
Run started:2026-12-12 21:29:42.573320+00:00

Test results:
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests\ru\hse\client\TestServerClientSystem.py:5:0
4	from pathlib import Path
5	from subprocess import PIPE, Popen, TimeoutExpired
6	from uuid import uuid4

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:52:13
51	        jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
52	        with Popen(
53	            [java, "-jar", str(jar)],
54	            cwd=tmp_path_factory.mktemp("accounts"),
55	            stdin=PIPE,
56	            text=True,
57	        ) as process:
58	            try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:80:8
79	        # assert
80	        assert account is not None
81	        assert type(account.active_session) is int

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:81:8
80	        assert account is not None
81	        assert type(account.active_session) is int
82	        assert self.client.get_balance(account) == 0.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:82:8
81	        assert type(account.active_session) is int
82	        assert self.client.get_balance(account) == 0.0
83	        assert self.client.logout(account) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:83:8
82	        assert self.client.get_balance(account) == 0.0
83	        assert self.client.logout(account) is True
84	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:96:8
95	        # assert
96	        assert account is not None
97	        assert type(account.active_session) is int

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:97:8
96	        assert account is not None
97	        assert type(account.active_session) is int
98	        assert self.client.get_balance(account) == 0.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:98:8
97	        assert type(account.active_session) is int
98	        assert self.client.get_balance(account) == 0.0
99	        assert self.client.logout(account) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:99:8
98	        assert self.client.get_balance(account) == 0.0
99	        assert self.client.logout(account) is True
100	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:104:12
103	        try:
104	            assert self.client.get_balance(account) == 0.0
105	            assert self.client.deposit(account, 125.5) == 125.5

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:105:12
104	            assert self.client.get_balance(account) == 0.0
105	            assert self.client.deposit(account, 125.5) == 125.5
106	            assert self.client.withdraw(account, 25.5) == 100.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:106:12
105	            assert self.client.deposit(account, 125.5) == 125.5
106	            assert self.client.withdraw(account, 25.5) == 100.0
107	            with pytest.raises(OperationException) as error:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:109:12
108	                self.client.withdraw(account, 101.0)
109	            assert error.value.response.code == OperationResponse.NO_MONEY
110	            assert self.client.get_balance(account) == 100.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:110:12
109	            assert error.value.response.code == OperationResponse.NO_MONEY
110	            assert self.client.get_balance(account) == 100.0
111	        finally:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:19:27
18	        correct_login = "user"
19	        correct_password = "somePassword"
20	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:34:8
33	        # assert
34	        assert account is not None, "Account is null after succeed login"
35	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:35:8
34	        assert account is not None, "Account is null after succeed login"
35	        assert account.active_session == correct_session, "Account session is incorrect"
36	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:36:8
35	        assert account.active_session == correct_session, "Account session is incorrect"
36	        assert (
37	            len(account_manager.get_exceptions()) == 0
38	        ), "Exceptions should be empty after successful login"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:43:29
42	        correct_login = "user"
43	        incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
44	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:63:8
62	        # assert
63	        assert (
64	            account is None
65	        ), "Account is not null after login with invalid credentials"
66	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:66:8
65	        ), "Account is not null after login with invalid credentials"
66	        assert (
67	            len(exceptions) == 1
68	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
69	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:72:12
71	            response = exc.response
72	            assert (
73	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
74	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
75	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:75:12
74	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
75	            assert (
76	                response.body is None
77	            ), "Response body is not null after incorrect credentials call of login"
78	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:86:29
85	        correct_login = "user"
86	        incorrect_password = "somePassword"
87	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:103:8
102	        # Asserts
103	        assert (
104	            account is None
105	        ), "Account не должен быть создан при уже существующей авторизации"
106	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:106:8
105	        ), "Account не должен быть создан при уже существующей авторизации"
106	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
107	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:107:8
106	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
107	        assert isinstance(
108	            exc, OperationException
109	        ), "Исключение должно быть типа OperationException"
110	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:110:8
109	        ), "Исключение должно быть типа OperationException"
110	        assert (
111	            exc.response.body == correct_session
112	        ), f"Session_id в ответе отличается от {correct_session}"
113	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:113:8
112	        ), f"Session_id в ответе отличается от {correct_session}"
113	        assert (
114	            exc.response.code == OperationResponse.ALREADY_LOGGED
115	        ), "Неверный код ошибки ALREADY_LOGGED"
116	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:120:29
119	        correct_login = "user"
120	        incorrect_password = "somePassword"
121	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:140:8
139	        # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
140	        assert (
141	            account is None
142	        ), "Account is not null after already logged state from local cache for login"
143	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:143:8
142	        ), "Account is not null after already logged state from local cache for login"
143	        assert (
144	            len(exceptions) == 1
145	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
146	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:146:8
145	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
146	        assert isinstance(
147	            exc, OperationException
148	        ), "Response is null after already logged state from local cache for login"
149	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:149:8
148	        ), "Response is null after already logged state from local cache for login"
149	        assert (
150	            exc.response.body == correct_session
151	        ), "Response body is equal to already logged session after already logged state from local cache for login"
152	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:152:8
151	        ), "Response body is equal to already logged session after already logged state from local cache for login"
152	        assert (
153	            exc.response.code == OperationResponse.ALREADY_LOGGED
154	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
155	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:160:27
159	        correct_login = "user"
160	        correct_password = "somePassword"
161	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:179:8
178	        # assert
179	        assert (
180	            logout_result is True
181	        ), "False returned after succeed call of logout on correct state and credentials"
182	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:182:8
181	        ), "False returned after succeed call of logout on correct state and credentials"
182	        assert (
183	            len(account_manager.get_exceptions()) == 0
184	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
185	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:189:27
188	        correct_login = "user"
189	        correct_password = "somePassword"
190	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:209:8
208	        # assert
209	        assert (
210	            logout_result is False
211	        ), "Logout result is true for not_logged code from remote server during logout"
212	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:212:8
211	        ), "Logout result is true for not_logged code from remote server during logout"
212	        assert (
213	            len(account_manager.get_exceptions()) == 1
214	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
215	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:215:8
214	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
215	        assert (
216	            exc.response is not None
217	        ), "Response is null for not_logged code from remote server during logout"
218	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:218:8
217	        ), "Response is null for not_logged code from remote server during logout"
218	        assert (
219	            exc.response.body is None
220	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
221	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:221:8
220	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
221	        assert (
222	            exc.response.code == OperationResponse.NOT_LOGGED
223	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
224	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:228:27
227	        correct_login = "user"
228	        correct_password = "somePassword"
229	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:249:8
248	        # assert
249	        assert (
250	            logout_result is False
251	        ), "Logout result is true for logout call with no account in cache"
252	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:252:8
251	        ), "Logout result is true for logout call with no account in cache"
252	        assert (
253	            len(account_manager.get_exceptions()) == 1
254	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
255	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:255:8
254	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
255	        assert (
256	            exc.response is not None
257	        ), "Response is null for logout call with no account in cache"
258	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:258:8
257	        ), "Response is null for logout call with no account in cache"
258	        assert (
259	            exc.response.body is None
260	        ), "Response body is not null for logout call with no account in cache"
261	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:261:8
260	        ), "Response body is not null for logout call with no account in cache"
261	        assert (
262	            exc.response.code == OperationResponse.NOT_LOGGED
263	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
264	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:273:8
272	        exc = excinfo.value
273	        assert (
274	            exc is not None
275	        ), "Exception is null after account manager init with first null argument"
276	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:276:8
275	        ), "Exception is null after account manager init with first null argument"
276	        assert (
277	            exc.response is not None
278	        ), "Exception response is null after account manager init with first null argument"
279	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:279:8
278	        ), "Exception response is null after account manager init with first null argument"
279	        assert (
280	            exc.response.code == OperationResponse.NULL_ARGUMENT
281	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
282	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:282:8
281	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
282	        assert (
283	            exc.response.body is None
284	        ), "Exception response body is not null after account manager init with first null argument"
285	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:293:8
292	        exc = excinfo.value
293	        assert (
294	            exc is not None
295	        ), "Exception is null after account manager init with second null argument"
296	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:296:8
295	        ), "Exception is null after account manager init with second null argument"
296	        assert (
297	            exc.response is not None
298	        ), "Exception response is null after account manager init with second null argument"
299	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:299:8
298	        ), "Exception response is null after account manager init with second null argument"
299	        assert (
300	            exc.response.code == OperationResponse.NULL_ARGUMENT
301	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
302	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:302:8
301	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
302	        assert (
303	            exc.response.body is None
304	        ), "Exception response body is not null after account manager init with second null argument"
305	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:313:8
312	        exc = excinfo.value
313	        assert (
314	            exc is not None
315	        ), "Exception is null after account manager init with both null arguments"
316	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:316:8
315	        ), "Exception is null after account manager init with both null arguments"
316	        assert (
317	            exc.response is not None
318	        ), "Exception response is null after account manager init with both null arguments"
319	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:319:8
318	        ), "Exception response is null after account manager init with both null arguments"
319	        assert (
320	            exc.response.code == OperationResponse.NULL_ARGUMENT
321	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
322	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:322:8
321	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
322	        assert (
323	            exc.response.body is None
324	        ), "Exception response body is not null after account manager init with both null arguments"
325	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:339:8
338	        # Assert
339	        assert (
340	            account is None
341	        ), "Account is not null after login call with first null argument"
342	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:342:8
341	        ), "Account is not null after login call with first null argument"
342	        assert (
343	            len(exceptions) == 1
344	        ), "There are 0 or >1 exceptions after login call with first null argument"
345	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:345:8
344	        ), "There are 0 or >1 exceptions after login call with first null argument"
345	        assert (
346	            exc.response is not None
347	        ), "Exception response is null after login call with first null argument"
348	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:348:8
347	        ), "Exception response is null after login call with first null argument"
348	        assert (
349	            exc.response.code == OperationResponse.NULL_ARGUMENT
350	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
351	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:351:8
350	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
351	        assert (
352	            exc.response.body is None
353	        ), "Exception response body is not null after login call with first null argument"
354	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:365:8
364	        # assert
365	        assert (
366	            account is None
367	        ), "Account is not null after login call with second null argument"
368	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:368:8
367	        ), "Account is not null after login call with second null argument"
368	        assert (
369	            len(exceptions) == 1
370	        ), "There are 0 or >1 exceptions after login call with second null argument"
371	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:371:8
370	        ), "There are 0 or >1 exceptions after login call with second null argument"
371	        assert (
372	            exc.response is not None
373	        ), "Exception response is null after login call with second null argument"
374	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:374:8
373	        ), "Exception response is null after login call with second null argument"
374	        assert (
375	            exc.response.code == OperationResponse.NULL_ARGUMENT
376	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
377	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:377:8
376	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
377	        assert (
378	            exc.response.body is None
379	        ), "Exception response body is not null after login call with second null argument"
380	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:391:8
390	        # assert
391	        assert (
392	            not logout_result
393	        ), "Logout result is true after logout call with null argument"
394	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:394:8
393	        ), "Logout result is true after logout call with null argument"
394	        assert (
395	            len(exceptions) == 1
396	        ), "There are 0 or >1 exceptions after logout call with null argument"
397	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:397:8
396	        ), "There are 0 or >1 exceptions after logout call with null argument"
397	        assert (
398	            exc.response is not None
399	        ), "Exception response is null after logout call with null argument"
400	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:400:8
399	        ), "Exception response is null after logout call with null argument"
400	        assert (
401	            exc.response.code == OperationResponse.NULL_ARGUMENT
402	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
403	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:403:8
402	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
403	        assert (
404	            exc.response.body is None
405	        ), "Exception response body is not null after logout call with null argument"
406	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:410:27
409	        correct_login = "user"
410	        correct_password = "somePassword"
411	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:433:8
432	        # assert
433	        assert (
434	            not logout_result
435	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
436	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:436:8
435	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
436	        assert (
437	            len(exceptions) == 1
438	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
439	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:439:8
438	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
439	        assert (
440	            exc.response is not None
441	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
442	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:442:8
441	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
442	        assert (
443	            exc.response.code == OperationResponse.INCORRECT_SESSION
444	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
445	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:445:8
444	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
445	        assert (
446	            exc.response.body is None
447	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:27:8
26	        # assert
27	        assert (
28	            response is not None
29	        ), "Deposit function return is null for connection error"
30	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:30:8
29	        ), "Deposit function return is null for connection error"
30	        assert (
31	            response.code == OperationResponse.CONNECTION_ERROR
32	        ), "Error code incorrect during deposit"
33	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:33:8
32	        ), "Error code incorrect during deposit"
33	        assert response.body is None, "Body should be null for connection error"
34	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:57:8
56	        # assert
57	        assert response is not None, "Response is null for correct deposit"
58	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:58:8
57	        assert response is not None, "Response is null for correct deposit"
58	        assert (
59	            response.code == OperationResponse.SUCCEED
60	        ), "Response code is not succeed for correct deposit"
61	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:61:8
60	        ), "Response code is not succeed for correct deposit"
61	        assert (
62	            response.body is not None
63	        ), "Response data field is null for correct deposit"
64	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:64:8
63	        ), "Response data field is null for correct deposit"
64	        assert isinstance(
65	            response.body, float
66	        ), "Response data field value has incorrect type for correct deposit"
67	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:67:8
66	        ), "Response data field value has incorrect type for correct deposit"
67	        assert math.isclose(
68	            response.body, delta_correct, rel_tol=1e-3
69	        ), "Returned balance after correct deposit is not equal to value added by deposit"
70	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:99:8
98	        code_message = OperationResponse.code_to_error_message(exception_code)
99	        assert (
100	            response is not None
101	        ), f"Response is null on deposit with system code({code_message})"
102	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:102:8
101	        ), f"Response is null on deposit with system code({code_message})"
102	        assert (
103	            response.code == exception_code
104	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
105	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:105:8
104	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
105	        assert (
106	            response.body is None
107	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
108	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:121:8
120	        # assert
121	        assert (
122	            response is not None
123	        ), "Response is not null for withdraw on not connected account"
124	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:124:8
123	        ), "Response is not null for withdraw on not connected account"
124	        assert (
125	            response.code == OperationResponse.CONNECTION_ERROR
126	        ), "Response code is not connection error for not connected account and withdraw call"
127	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:127:8
126	        ), "Response code is not connection error for not connected account and withdraw call"
127	        assert (
128	            response.body is None
129	        ), "Response code is not null for withdraw on not connected account"
130	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:152:8
151	        # Assert
152	        assert response is not None, "Response is null for too-much call on withdraw"
153	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:153:8
152	        assert response is not None, "Response is null for too-much call on withdraw"
153	        assert (
154	            response.code == OperationResponse.NO_MONEY
155	        ), "Response code is not NO_MONEY for too-much withdraw call"
156	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:156:8
155	        ), "Response code is not NO_MONEY for too-much withdraw call"
156	        assert math.isclose(
157	            response.body, init_balance, rel_tol=1e-3
158	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
159	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:187:8
186	        # assert
187	        assert response is not None, "Response is null for correct withdraw"
188	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:188:8
187	        assert response is not None, "Response is null for correct withdraw"
188	        assert (
189	            response.code == OperationResponse.SUCCEED
190	        ), "Response code is not Succeed for correct withdraw"
191	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:191:8
190	        ), "Response code is not Succeed for correct withdraw"
191	        assert (
192	            response.body is not None
193	        ), "Response data is null when it needs to be not-null for correct withdraw"
194	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:194:8
193	        ), "Response data is null when it needs to be not-null for correct withdraw"
194	        assert isinstance(
195	            response.body, float
196	        ), "Response data type is not Double as expected for correct withdraw"
197	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:197:8
196	        ), "Response data type is not Double as expected for correct withdraw"
197	        assert math.isclose(
198	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
199	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
200	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:227:8
226	        # assert
227	        assert (
228	            response is not None
229	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
230	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:230:8
229	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
230	        assert (
231	            response.code == exception_code
232	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
233	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:233:8
232	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
233	        assert (
234	            response.body is None
235	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
236	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:248:8
247	        # assert
248	        assert (
249	            response is not None
250	        ), "Response is null for getBalance on not connected account"
251	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:251:8
250	        ), "Response is null for getBalance on not connected account"
251	        assert (
252	            response.code == OperationResponse.CONNECTION_ERROR
253	        ), "Expected CONNECTION_ERROR but got Connection error in getBalance test"
254	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:254:8
253	        ), "Expected CONNECTION_ERROR but got Connection error in getBalance test"
254	        assert (
255	            response.body is None
256	        ), "Response data body should be None when no dataSource initialized"
257	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:277:8
276	
277	        assert response is not None, "Response is null for correct getBalance"
278	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:278:8
277	        assert response is not None, "Response is null for correct getBalance"
278	        assert (
279	            response.code == OperationResponse.SUCCEED
280	        ), "Response code is not succeed for correct getBalance"
281	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:281:8
280	        ), "Response code is not succeed for correct getBalance"
281	        assert (
282	            response.body is not None
283	        ), "Response data is null where it needs to be not null for correct getBalance"
284	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:284:8
283	        ), "Response data is null where it needs to be not null for correct getBalance"
284	        assert isinstance(
285	            response.body, float
286	        ), "Response data have incorrect type for correct getBalance"
287	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:287:8
286	        ), "Response data have incorrect type for correct getBalance"
287	        assert math.isclose(
288	            response.body, init_balance, rel_tol=1e-3
289	        ), "Response data is not equal to balance according to correct getBalance"
290	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:318:8
317	        # assert
318	        assert (
319	            response is not None
320	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
321	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:321:8
320	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
321	        assert (
322	            response.code == exception_code
323	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
324	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:324:8
323	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
324	        assert (
325	            response.body is None
326	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
327	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:336:8
335	        # assert
336	        assert (
337	            correct_login == account.get_login()
338	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:35:8
34	        # assert
35	        assert account is not None, "Account is null after succeed login"
36	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:36:8
35	        assert account is not None, "Account is null after succeed login"
36	        assert (
37	            account.active_session == session_id
38	        ), "Active session incorrect after correct login"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:51:27
50	        correct_login = "someLogin"
51	        correct_password = "somePassword"
52	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:69:8
68	        # assert
69	        assert (
70	            excinfo.value.response.code == exception_code
71	        ), "Exception code is not relevant to server answer"
72	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:76:27
75	        correct_login = "someLogin"
76	        correct_password = "somePassword"
77	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:99:8
98	        # assert
99	        assert (
100	            a is not None
101	        ), "Login - logout - login sequence needs to be succeed but it is not"
102	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:106:27
105	        correct_login = "someLogin"
106	        correct_password = "somePassword"
107	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:128:8
127	        exc = excinfo.value
128	        assert (
129	            exc.response.code == OperationResponse.ALREADY_LOGGED
130	        ), "Logout failed after succeed local login"
131	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:136:27
135	        correct_login = "someLogin"
136	        correct_password = "somePassword"
137	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:158:8
157	        # assert
158	        assert (
159	            exc is not None
160	        ), "server returned not logged logout is not resulted by non-empty exeption"
161	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:161:8
160	        ), "server returned not logged logout is not resulted by non-empty exeption"
161	        assert (
162	            exc.response is not None
163	        ), "server returned not logged logout causes null response"
164	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:164:8
163	        ), "server returned not logged logout causes null response"
164	        assert (
165	            exc.response.code == OperationResponse.NOT_LOGGED
166	        ), "server returned not logged logout causes non NOT LOGGER return code"
167	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:183:8
182	        exc = exc_info.value
183	        assert (
184	            exc is not None
185	        ), "not logged logout is not resulted by non-empty exeption"
186	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:186:8
185	        ), "not logged logout is not resulted by non-empty exeption"
186	        assert exc.response is not None, "not logged logout causes null response"
187	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:187:8
186	        assert exc.response is not None, "not logged logout causes null response"
187	        assert (
188	            exc.response.code == OperationResponse.NOT_LOGGED
189	        ), "not logged logout causes non NOT LOGGER return code"
190	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:194:27
193	        correct_login = "someLogin"
194	        correct_password = "somePassword"
195	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:213:8
212	        # assert
213	        assert result is True, "Logout not succeed but it tends to be so"
214	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:225:27
224	        correct_login = "someLogin"
225	        correct_password = "somePassword"
226	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:246:8
245	        exc = exc_info.value
246	        assert (
247	            exc.response is not None
248	        ), "Exception responce object is null after incorrect login"
249	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:249:8
248	        ), "Exception responce object is null after incorrect login"
249	        assert (
250	            exc.response.code == exception_code
251	        ), "Exception code is not relevant to server answer"
252	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:256:27
255	        correct_login = "someLogin"
256	        correct_password = "somePassword"
257	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:279:8
278	        # assert
279	        assert (
280	            exc is not None
281	        ), "second attempt logout is not resulted by non-empty exeption"
282	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:282:8
281	        ), "second attempt logout is not resulted by non-empty exeption"
282	        assert exc.response is not None, "second attempt logout causes null response"
283	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:283:8
282	        assert exc.response is not None, "second attempt logout causes null response"
283	        assert (
284	            exc.response.code == OperationResponse.NOT_LOGGED
285	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:19:27
18	        correct_login = "someLogin"
19	        correct_password = "somePassword"
20	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:41:8
40	        # assert (сохраняем оригинальный текст)
41	        assert start_balance == ret_balance, "Start balance not equal to expected one"
42	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:46:27
45	        correct_login = "someLogin"
46	        correct_password = "somePassword"
47	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:76:8
75	        # assert (сохраняем оригинальный текст)
76	        assert (
77	            exc.response is not None
78	        ), "Exception responce is null during incorrect getBalance"
79	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:79:8
78	        ), "Exception responce is null during incorrect getBalance"
79	        assert (
80	            exc.response.code == OperationResponse.NOT_LOGGED
81	        ), "Exception code is not relevant to server answer during incorrect getBalance"
82	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:94:27
93	        correct_login = "someLogin"
94	        correct_password = "somePassword"
95	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:123:8
122	        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
123	        assert (
124	            exc.response is not None
125	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
126	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:126:8
125	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
126	        assert (
127	            exc.response.code == exception_code
128	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
129	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:133:27
132	        correct_login = "someLogin"
133	        correct_password = "somePassword"
134	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:153:8
152	        # assert
153	        assert (
154	            ret_balance == delta_correct_deposit
155	        ), "returned balance after correct deposit not equal to expected one"
156	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:160:27
159	        correct_login = "someLogin"
160	        correct_password = "somePassword"
161	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:184:8
183	        # assert
184	        assert (
185	            ret_balance == delta_correct_deposit
186	        ), "getBalance after correct deposit not equal to expected one"
187	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:191:27
190	        correct_login = "someLogin"
191	        correct_password = "somePassword"
192	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:221:8
220	        # assert
221	        assert (
222	            exc.response is not None
223	        ), "Exception responce is null for exception on incorrect deposit"
224	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:224:8
223	        ), "Exception responce is null for exception on incorrect deposit"
224	        assert (
225	            exc.response.code == OperationResponse.NOT_LOGGED
226	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
227	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:231:27
230	        correct_login = "someLogin"
231	        correct_password = "somePassword"
232	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:260:8
259	            Client.deposit(a, delta_correct_deposit)
260	        assert error.value.response.code == OperationResponse.NOT_LOGGED
261	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:268:8
267	        # assert
268	        assert (
269	            start_balance == balance_after
270	        ), "After not logged deposit balance was changed"
271	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:283:27
282	        correct_login = "someLogin"
283	        correct_password = "somePassword"
284	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:305:8
304	        # assert
305	        assert (
306	            exception_code == exc.response.code
307	        ), "Exception code is not relevant to server answer"
308	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:320:27
319	        correct_login = "someLogin"
320	        correct_password = "somePassword"
321	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:343:8
342	            Client.deposit(a, delta_correct_deposit)
343	        assert error.value.response.code == exception_code
344	        client.logout(a)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:351:8
350	        # assert
351	        assert (
352	            start_balance == balance_after_deposit
353	        ), "After unsucceed not logged deposit balance was changed"
354	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:358:27
357	        correct_login = "someLogin"
358	        correct_password = "somePassword"
359	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:381:8
380	        # assert
381	        assert (
382	            exception.response is not None
383	        ), "Response is null for no-money call of withdraw"
384	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:384:8
383	        ), "Response is null for no-money call of withdraw"
384	        assert (
385	            exception.response.code == OperationResponse.NO_MONEY
386	        ), "Return code is not NO MONEY for no-money call of withdraw"
387	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:387:8
386	        ), "Return code is not NO MONEY for no-money call of withdraw"
387	        assert (
388	            exception.response.body == initial_balance
389	        ), "Response body does not contain initial balance for no-money call of withdraw"
390	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:394:27
393	        correct_login = "someLogin"
394	        correct_password = "somePassword"
395	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:419:8
418	        # assert
419	        assert (
420	            actual_balance == deposit_amount - withdraw_amount
421	        ), "Incorrect balance after successful withdraw"
422	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:426:27
425	        correct_login = "someLogin"
426	        correct_password = "somePassword"
427	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:455:8
454	        # assert (сохранён оригинальный assert-текст)
455	        assert ret_balance == (
456	            delta_deposit - delta_withdraw
457	        ), "getBalance after correct withdraw not equal to expected one"
458	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:462:27
461	        correct_login = "someLogin"
462	        correct_password = "somePassword"
463	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:490:8
489	        # assert
490	        assert (
491	            exc.response is not None
492	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
493	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:493:8
492	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
493	        assert (
494	            exc.response.code == OperationResponse.NOT_LOGGED
495	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
496	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:500:27
499	        correct_login = "someLogin"
500	        correct_password = "somePassword"
501	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:528:8
527	            Client.withdraw(account, delta_withdraw)
528	        assert error.value.response.code == OperationResponse.NOT_LOGGED
529	        new_account = client.login(correct_login, correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:535:8
534	        # assert
535	        assert (
536	            balance_after == start_balance
537	        ), "After not logged withdraw balance was changed"
538	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:550:27
549	        correct_login = "someLogin"
550	        correct_password = "somePassword"
551	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:572:8
571	        # assert
572	        assert (
573	            exc.response is not None
574	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
575	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:575:8
574	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
575	        assert (
576	            exc.response.code == exception_code
577	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
578	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:590:27
589	        correct_login = "someLogin"
590	        correct_password = "somePassword"
591	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:613:8
612	            Client.withdraw(a, delta_correct_withdraw)
613	        assert error.value.response.code == exception_code
614	        client.logout(a)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:621:8
620	        # assert
621	        assert (
622	            balance_after_withdraw == start_balance
623	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:17:4
16	    response = R.from_string(encoded)
17	    assert response.code == R.INCORRECT_RESPONSE
18	    assert response.body.code == R.SUCCEED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:18:4
17	    assert response.code == R.INCORRECT_RESPONSE
18	    assert response.body.code == R.SUCCEED
19	    assert response.body.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:19:4
18	    assert response.body.code == R.SUCCEED
19	    assert response.body.body == value
20	    assert str(response.body) == ("SUCCEED" if value is None else f"SUCCEED[{value}]")

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:20:4
19	    assert response.body.body == value
20	    assert str(response.body) == ("SUCCEED" if value is None else f"SUCCEED[{value}]")
21	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:26:4
25	    response = R.from_string(invalid)
26	    assert response.code == R.UNDEFINED_ERROR
27	    assert response.body == invalid

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:27:4
26	    assert response.code == R.UNDEFINED_ERROR
27	    assert response.body == invalid
28	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:38:4
37	    auth.register.assert_called_once_with("login", "encoded_sample")
38	    assert client.get_balance(account) == 12.5
39	    storage.get_balance.assert_called_once_with("login", 0)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:40:4
39	    storage.get_balance.assert_called_once_with("login", 0)
40	    assert client.logout(account)
41	    auth.logout.assert_called_once_with("login", 0)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:44:4
43	        client.get_balance(account)
44	    assert error.value.response.code == R.NOT_LOGGED
45	    storage.get_balance.assert_called_once()

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:53:4
52	        Client(auth, Mock()).register("login", "sample")
53	    assert error.value.response.code == R.ALREADY_INITIATED
54	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:60:4
59	    client = Client(auth, Mock())
60	    assert client.login("user", "sample") is None
61	    manager = client.get_account_manager()

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:62:4
61	    manager = client.get_account_manager()
62	    assert manager.active_accounts == {}
63	    assert manager.get_exceptions()[0].response.code == R.INCORRECT_RESPONSE

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:63:4
62	    assert manager.active_accounts == {}
63	    assert manager.get_exceptions()[0].response.code == R.INCORRECT_RESPONSE
64	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:74:4
73	        Client.deposit(account, 1.5)
74	    assert error.value.response.code == R.INCORRECT_SESSION
75	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:81:4
80	    response = ApiClient("https://example.test/").withdraw("a", 0, 3.0)
81	    assert response.body == 5.0
82	    post.assert_called_once_with(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:99:8
98	    with patch("requests.post", side_effect=exception):
99	        assert ApiClient("https://example.test").get_balance("a", 1).code == code
100	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:105:4
104	    connect.side_effect = [OSError(), OSError()]
105	    assert not ApiClient("http://localhost:7000").ping("localhost", 1)
106	    assert connect.call_count == 2

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\test_regressions.py:106:4
105	    assert not ApiClient("http://localhost:7000").ping("localhost", 1)
106	    assert connect.call_count == 2
107	    connect.assert_called_with(("localhost", 7000), timeout=3)

--------------------------------------------------

Code scanned:
	Total lines of code: 1397
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 207
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 175
Files skipped (0):
````

**Итоговый код возврата — 3**
