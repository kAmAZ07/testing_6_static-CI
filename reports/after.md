# Результаты проверок

Python 3.12.9 · Windows · локальный запуск

## Black · код 0

`black -W 1 --check --diff src tests scripts vulture_whitelist.py`

````text
All done! ✨ 🍰 ✨
20 files would be left unchanged.
````

## Flake8 · код 0

`flake8 -j 1 src --extend-ignore=CCR001`

````text

````

## Complexity · код 0

`flake8 -j 1 src --max-cognitive-complexity=7 --select=CCR001`

````text

````

## Pyrefly · код 0

`pyrefly check --config pyrefly.toml`

````text
 INFO Checking project configured at `.\pyrefly.toml`
 INFO 0 errors
````

## Vulture · код 0

`vulture src vulture_whitelist.py`

````text

````

## Bandit · код 0

`bandit -r src`

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.9
Run started:2026-12-12 21:32:24.201245+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 513
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
````

## Pytest · код 0

`pytest -q --tb=short`

````text
........................................................................ [ 79%]
...................                                                      [100%]
91 passed in 9.75s
````

**Итоговый код возврата — 0**
