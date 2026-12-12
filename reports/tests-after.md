# Результаты проверок

Python 3.12.9 · Windows · локальный запуск

## Vulture tests · код 3

`vulture tests`

````text
tests\ru\hse\client\test_regressions.py:104: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerClientSystem.py:43: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:247: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:456: unused attribute 'side_effect' (60% confidence)
````

## Bandit tests · код 1

`bandit -r tests`

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.9
Run started:2026-12-12 21:38:38.424538+00:00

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
   Location: tests\ru\hse\client\TestServerClientSystem.py:77:8
76	
77	        assert account is not None
78	        assert type(account.active_session) is int

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:78:8
77	        assert account is not None
78	        assert type(account.active_session) is int
79	        assert self.client.get_balance(account) == 0.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:79:8
78	        assert type(account.active_session) is int
79	        assert self.client.get_balance(account) == 0.0
80	        assert self.client.logout(account) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:80:8
79	        assert self.client.get_balance(account) == 0.0
80	        assert self.client.logout(account) is True
81	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:90:8
89	
90	        assert account is not None
91	        assert type(account.active_session) is int

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:91:8
90	        assert account is not None
91	        assert type(account.active_session) is int
92	        assert self.client.get_balance(account) == 0.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:92:8
91	        assert type(account.active_session) is int
92	        assert self.client.get_balance(account) == 0.0
93	        assert self.client.logout(account) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:93:8
92	        assert self.client.get_balance(account) == 0.0
93	        assert self.client.logout(account) is True
94	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:98:12
97	        try:
98	            assert self.client.get_balance(account) == 0.0
99	            assert self.client.deposit(account, 125.5) == 125.5

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:99:12
98	            assert self.client.get_balance(account) == 0.0
99	            assert self.client.deposit(account, 125.5) == 125.5
100	            assert self.client.withdraw(account, 25.5) == 100.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:100:12
99	            assert self.client.deposit(account, 125.5) == 125.5
100	            assert self.client.withdraw(account, 25.5) == 100.0
101	            with pytest.raises(OperationException) as error:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:103:12
102	                self.client.withdraw(account, 101.0)
103	            assert error.value.response.code == OperationResponse.NO_MONEY
104	            assert self.client.get_balance(account) == 100.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:104:12
103	            assert error.value.response.code == OperationResponse.NO_MONEY
104	            assert self.client.get_balance(account) == 100.0
105	        finally:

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
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:30:8
29	
30	        assert account is not None
31	        assert account.active_session == correct_session

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:31:8
30	        assert account is not None
31	        assert account.active_session == correct_session
32	        assert len(account_manager.get_exceptions()) == 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:32:8
31	        assert account.active_session == correct_session
32	        assert len(account_manager.get_exceptions()) == 0
33	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:36:29
35	        correct_login = "user"
36	        incorrect_password = "wrongPassword"
37	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:47:8
46	
47	        assert account is None
48	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:48:8
47	        assert account is None
48	        assert len(exceptions) == 1
49	        assert isinstance(exceptions[0], OperationException)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:49:8
48	        assert len(exceptions) == 1
49	        assert isinstance(exceptions[0], OperationException)
50	        response = exceptions[0].response

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:51:8
50	        response = exceptions[0].response
51	        assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
52	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:52:8
51	        assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
52	        assert response.body is None
53	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:56:29
55	        correct_login = "user"
56	        incorrect_password = "somePassword"
57	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:69:8
68	
69	        assert account is None
70	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:70:8
69	        assert account is None
70	        assert len(exceptions) == 1
71	        assert isinstance(exc, OperationException)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:71:8
70	        assert len(exceptions) == 1
71	        assert isinstance(exc, OperationException)
72	        assert exc.response.body == correct_session

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:72:8
71	        assert isinstance(exc, OperationException)
72	        assert exc.response.body == correct_session
73	        assert exc.response.code == OperationResponse.ALREADY_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:73:8
72	        assert exc.response.body == correct_session
73	        assert exc.response.code == OperationResponse.ALREADY_LOGGED
74	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:77:29
76	        correct_login = "user"
77	        incorrect_password = "somePassword"
78	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:91:8
90	
91	        assert account is None
92	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:92:8
91	        assert account is None
92	        assert len(exceptions) == 1
93	        assert isinstance(exc, OperationException)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:93:8
92	        assert len(exceptions) == 1
93	        assert isinstance(exc, OperationException)
94	        assert exc.response.body == correct_session

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:94:8
93	        assert isinstance(exc, OperationException)
94	        assert exc.response.body == correct_session
95	        assert exc.response.code == OperationResponse.ALREADY_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:95:8
94	        assert exc.response.body == correct_session
95	        assert exc.response.code == OperationResponse.ALREADY_LOGGED
96	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:99:27
98	        correct_login = "user"
99	        correct_password = "somePassword"
100	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:114:8
113	
114	        assert logout_result is True
115	        assert len(account_manager.get_exceptions()) == 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:115:8
114	        assert logout_result is True
115	        assert len(account_manager.get_exceptions()) == 0
116	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:119:27
118	        correct_login = "user"
119	        correct_password = "somePassword"
120	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:135:8
134	
135	        assert logout_result is False
136	        assert len(account_manager.get_exceptions()) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:136:8
135	        assert logout_result is False
136	        assert len(account_manager.get_exceptions()) == 1
137	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:137:8
136	        assert len(account_manager.get_exceptions()) == 1
137	        assert exc.response is not None
138	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:138:8
137	        assert exc.response is not None
138	        assert exc.response.body is None
139	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:139:8
138	        assert exc.response.body is None
139	        assert exc.response.code == OperationResponse.NOT_LOGGED
140	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:143:27
142	        correct_login = "user"
143	        correct_password = "somePassword"
144	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:160:8
159	
160	        assert logout_result is False
161	        assert len(account_manager.get_exceptions()) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161:8
160	        assert logout_result is False
161	        assert len(account_manager.get_exceptions()) == 1
162	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:162:8
161	        assert len(account_manager.get_exceptions()) == 1
162	        assert exc.response is not None
163	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:163:8
162	        assert exc.response is not None
163	        assert exc.response.body is None
164	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:164:8
163	        assert exc.response.body is None
164	        assert exc.response.code == OperationResponse.NOT_LOGGED
165	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:171:8
170	        exc = excinfo.value
171	        assert exc is not None
172	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:172:8
171	        assert exc is not None
172	        assert exc.response is not None
173	        assert exc.response.code == OperationResponse.NULL_ARGUMENT

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:173:8
172	        assert exc.response is not None
173	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
174	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:174:8
173	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
174	        assert exc.response.body is None
175	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:181:8
180	        exc = excinfo.value
181	        assert exc is not None
182	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:182:8
181	        assert exc is not None
182	        assert exc.response is not None
183	        assert exc.response.code == OperationResponse.NULL_ARGUMENT

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:183:8
182	        assert exc.response is not None
183	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
184	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:184:8
183	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
184	        assert exc.response.body is None
185	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:191:8
190	        exc = excinfo.value
191	        assert exc is not None
192	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:192:8
191	        assert exc is not None
192	        assert exc.response is not None
193	        assert exc.response.code == OperationResponse.NULL_ARGUMENT

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:193:8
192	        assert exc.response is not None
193	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
194	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:194:8
193	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
194	        assert exc.response.body is None
195	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:203:8
202	
203	        assert account is None
204	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:204:8
203	        assert account is None
204	        assert len(exceptions) == 1
205	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:205:8
204	        assert len(exceptions) == 1
205	        assert exc.response is not None
206	        assert exc.response.code == OperationResponse.NULL_ARGUMENT

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:206:8
205	        assert exc.response is not None
206	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
207	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:207:8
206	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
207	        assert exc.response.body is None
208	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:216:8
215	
216	        assert account is None
217	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:217:8
216	        assert account is None
217	        assert len(exceptions) == 1
218	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:218:8
217	        assert len(exceptions) == 1
218	        assert exc.response is not None
219	        assert exc.response.code == OperationResponse.NULL_ARGUMENT

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:219:8
218	        assert exc.response is not None
219	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
220	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:220:8
219	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
220	        assert exc.response.body is None
221	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:229:8
228	
229	        assert not logout_result
230	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:230:8
229	        assert not logout_result
230	        assert len(exceptions) == 1
231	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:231:8
230	        assert len(exceptions) == 1
231	        assert exc.response is not None
232	        assert exc.response.code == OperationResponse.NULL_ARGUMENT

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:232:8
231	        assert exc.response is not None
232	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
233	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:233:8
232	        assert exc.response.code == OperationResponse.NULL_ARGUMENT
233	        assert exc.response.body is None
234	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:237:27
236	        correct_login = "user"
237	        correct_password = "somePassword"
238	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:256:8
255	
256	        assert not logout_result
257	        assert len(exceptions) == 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:257:8
256	        assert not logout_result
257	        assert len(exceptions) == 1
258	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:258:8
257	        assert len(exceptions) == 1
258	        assert exc.response is not None
259	        assert exc.response.code == OperationResponse.INCORRECT_SESSION

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:259:8
258	        assert exc.response is not None
259	        assert exc.response.code == OperationResponse.INCORRECT_SESSION
260	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:260:8
259	        assert exc.response.code == OperationResponse.INCORRECT_SESSION
260	        assert exc.response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:24:8
23	
24	        assert response is not None
25	        assert response.code == OperationResponse.CONNECTION_ERROR

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:25:8
24	        assert response is not None
25	        assert response.code == OperationResponse.CONNECTION_ERROR
26	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:26:8
25	        assert response.code == OperationResponse.CONNECTION_ERROR
26	        assert response.body is None
27	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:43:8
42	
43	        assert response is not None
44	        assert response.code == OperationResponse.SUCCEED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:44:8
43	        assert response is not None
44	        assert response.code == OperationResponse.SUCCEED
45	        assert response.body is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:45:8
44	        assert response.code == OperationResponse.SUCCEED
45	        assert response.body is not None
46	        assert isinstance(response.body, float)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:46:8
45	        assert response.body is not None
46	        assert isinstance(response.body, float)
47	        assert math.isclose(response.body, delta_correct, rel_tol=0.001)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:47:8
46	        assert isinstance(response.body, float)
47	        assert math.isclose(response.body, delta_correct, rel_tol=0.001)
48	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:70:8
69	
70	        assert response is not None
71	        assert response.code == exception_code

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:71:8
70	        assert response is not None
71	        assert response.code == exception_code
72	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:72:8
71	        assert response.code == exception_code
72	        assert response.body is None
73	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:83:8
82	
83	        assert response is not None
84	        assert response.code == OperationResponse.CONNECTION_ERROR

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:84:8
83	        assert response is not None
84	        assert response.code == OperationResponse.CONNECTION_ERROR
85	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:85:8
84	        assert response.code == OperationResponse.CONNECTION_ERROR
85	        assert response.body is None
86	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:103:8
102	
103	        assert response is not None
104	        assert response.code == OperationResponse.NO_MONEY

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:104:8
103	        assert response is not None
104	        assert response.code == OperationResponse.NO_MONEY
105	        assert math.isclose(response.body, init_balance, rel_tol=0.001)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:105:8
104	        assert response.code == OperationResponse.NO_MONEY
105	        assert math.isclose(response.body, init_balance, rel_tol=0.001)
106	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:129:8
128	
129	        assert response is not None
130	        assert response.code == OperationResponse.SUCCEED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:130:8
129	        assert response is not None
130	        assert response.code == OperationResponse.SUCCEED
131	        assert response.body is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:131:8
130	        assert response.code == OperationResponse.SUCCEED
131	        assert response.body is not None
132	        assert isinstance(response.body, float)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:132:8
131	        assert response.body is not None
132	        assert isinstance(response.body, float)
133	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:133:8
132	        assert isinstance(response.body, float)
133	        assert math.isclose(
134	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=0.001
135	        )
136	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:158:8
157	
158	        assert response is not None
159	        assert response.code == exception_code

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:159:8
158	        assert response is not None
159	        assert response.code == exception_code
160	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:160:8
159	        assert response.code == exception_code
160	        assert response.body is None
161	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:170:8
169	
170	        assert response is not None
171	        assert response.code == OperationResponse.CONNECTION_ERROR

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:171:8
170	        assert response is not None
171	        assert response.code == OperationResponse.CONNECTION_ERROR
172	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:172:8
171	        assert response.code == OperationResponse.CONNECTION_ERROR
172	        assert response.body is None
173	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:189:8
188	
189	        assert response is not None
190	        assert response.code == OperationResponse.SUCCEED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:190:8
189	        assert response is not None
190	        assert response.code == OperationResponse.SUCCEED
191	        assert response.body is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:191:8
190	        assert response.code == OperationResponse.SUCCEED
191	        assert response.body is not None
192	        assert isinstance(response.body, float)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:192:8
191	        assert response.body is not None
192	        assert isinstance(response.body, float)
193	        assert math.isclose(response.body, init_balance, rel_tol=0.001)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:193:8
192	        assert isinstance(response.body, float)
193	        assert math.isclose(response.body, init_balance, rel_tol=0.001)
194	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:216:8
215	
216	        assert response is not None
217	        assert response.code == exception_code

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:217:8
216	        assert response is not None
217	        assert response.code == exception_code
218	        assert response.body is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:218:8
217	        assert response.code == exception_code
218	        assert response.body is None
219	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:225:8
224	
225	        assert correct_login == account.get_login()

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
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:31:8
30	
31	        assert account is not None
32	        assert account.active_session == session_id

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:32:8
31	        assert account is not None
32	        assert account.active_session == session_id
33	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:44:27
43	        correct_login = "someLogin"
44	        correct_password = "somePassword"
45	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:56:8
55	
56	        assert excinfo.value.response.code == exception_code
57	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:60:27
59	        correct_login = "someLogin"
60	        correct_password = "somePassword"
61	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:79:8
78	
79	        assert a is not None
80	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:83:27
82	        correct_login = "someLogin"
83	        correct_password = "somePassword"
84	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:97:8
96	        exc = excinfo.value
97	        assert exc.response.code == OperationResponse.ALREADY_LOGGED
98	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:101:27
100	        correct_login = "someLogin"
101	        correct_password = "somePassword"
102	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:119:8
118	
119	        assert exc is not None
120	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:120:8
119	        assert exc is not None
120	        assert exc.response is not None
121	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:121:8
120	        assert exc.response is not None
121	        assert exc.response.code == OperationResponse.NOT_LOGGED
122	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:135:8
134	        exc = exc_info.value
135	        assert exc is not None
136	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:136:8
135	        assert exc is not None
136	        assert exc.response is not None
137	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:137:8
136	        assert exc.response is not None
137	        assert exc.response.code == OperationResponse.NOT_LOGGED
138	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:141:27
140	        correct_login = "someLogin"
141	        correct_password = "somePassword"
142	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:156:8
155	
156	        assert result is True
157	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:167:27
166	        correct_login = "someLogin"
167	        correct_password = "somePassword"
168	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:182:8
181	        exc = exc_info.value
182	        assert exc.response is not None
183	        assert exc.response.code == exception_code

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:183:8
182	        assert exc.response is not None
183	        assert exc.response.code == exception_code
184	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:187:27
186	        correct_login = "someLogin"
187	        correct_password = "somePassword"
188	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:206:8
205	
206	        assert exc is not None
207	        assert exc.response is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:207:8
206	        assert exc is not None
207	        assert exc.response is not None
208	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:208:8
207	        assert exc.response is not None
208	        assert exc.response.code == OperationResponse.NOT_LOGGED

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
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:35:8
34	
35	        assert start_balance == ret_balance
36	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:39:27
38	        correct_login = "someLogin"
39	        correct_password = "somePassword"
40	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:61:8
60	
61	        assert exc.response is not None
62	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:62:8
61	        assert exc.response is not None
62	        assert exc.response.code == OperationResponse.NOT_LOGGED
63	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:74:27
73	        correct_login = "someLogin"
74	        correct_password = "somePassword"
75	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:92:8
91	
92	        assert exc.response is not None
93	        assert exc.response.code == exception_code

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:93:8
92	        assert exc.response is not None
93	        assert exc.response.code == exception_code
94	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:97:27
96	        correct_login = "someLogin"
97	        correct_password = "somePassword"
98	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:113:8
112	
113	        assert ret_balance == delta_correct_deposit
114	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:117:27
116	        correct_login = "someLogin"
117	        correct_password = "somePassword"
118	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:137:8
136	
137	        assert ret_balance == delta_correct_deposit
138	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:141:27
140	        correct_login = "someLogin"
141	        correct_password = "somePassword"
142	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:163:8
162	
163	        assert exc.response is not None
164	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:164:8
163	        assert exc.response is not None
164	        assert exc.response.code == OperationResponse.NOT_LOGGED
165	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:168:27
167	        correct_login = "someLogin"
168	        correct_password = "somePassword"
169	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:195:8
194	            Client.deposit(a, delta_correct_deposit)
195	        assert error.value.response.code == OperationResponse.NOT_LOGGED
196	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:201:8
200	
201	        assert start_balance == balance_after
202	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:213:27
212	        correct_login = "someLogin"
213	        correct_password = "somePassword"
214	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:230:8
229	
230	        assert exception_code == exc.response.code
231	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:242:27
241	        correct_login = "someLogin"
242	        correct_password = "somePassword"
243	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:263:8
262	            Client.deposit(a, delta_correct_deposit)
263	        assert error.value.response.code == exception_code
264	        client.logout(a)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:269:8
268	
269	        assert start_balance == balance_after_deposit
270	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:273:27
272	        correct_login = "someLogin"
273	        correct_password = "somePassword"
274	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:292:8
291	
292	        assert exception.response is not None
293	        assert exception.response.code == OperationResponse.NO_MONEY

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:293:8
292	        assert exception.response is not None
293	        assert exception.response.code == OperationResponse.NO_MONEY
294	        assert exception.response.body == initial_balance

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:294:8
293	        assert exception.response.code == OperationResponse.NO_MONEY
294	        assert exception.response.body == initial_balance
295	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:298:27
297	        correct_login = "someLogin"
298	        correct_password = "somePassword"
299	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:319:8
318	
319	        assert actual_balance == deposit_amount - withdraw_amount
320	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:323:27
322	        correct_login = "someLogin"
323	        correct_password = "somePassword"
324	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:348:8
347	
348	        assert ret_balance == delta_deposit - delta_withdraw
349	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:352:27
351	        correct_login = "someLogin"
352	        correct_password = "somePassword"
353	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:374:8
373	
374	        assert exc.response is not None
375	        assert exc.response.code == OperationResponse.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:375:8
374	        assert exc.response is not None
375	        assert exc.response.code == OperationResponse.NOT_LOGGED
376	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:379:27
378	        correct_login = "someLogin"
379	        correct_password = "somePassword"
380	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:405:8
404	            Client.withdraw(account, delta_withdraw)
405	        assert error.value.response.code == OperationResponse.NOT_LOGGED
406	        new_account = client.login(correct_login, correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:410:8
409	
410	        assert balance_after == start_balance
411	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:422:27
421	        correct_login = "someLogin"
422	        correct_password = "somePassword"
423	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:438:8
437	
438	        assert exc.response is not None
439	        assert exc.response.code == exception_code

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:439:8
438	        assert exc.response is not None
439	        assert exc.response.code == exception_code
440	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:451:27
450	        correct_login = "someLogin"
451	        correct_password = "somePassword"
452	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:472:8
471	            Client.withdraw(a, delta_correct_withdraw)
472	        assert error.value.response.code == exception_code
473	        client.logout(a)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:478:8
477	
478	        assert balance_after_withdraw == start_balance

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
	Total lines of code: 1103
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 208
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 176
Files skipped (0):
````

**Итоговый код возврата — 3**
