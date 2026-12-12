# ДЗ 6. Статический анализ и CI

Клиент для работы со счетами написан на Python. Три системных теста запускают Java-сервер из `server/`. Остальные 88 тестов используют моки или проверяют отдельные методы без сети.

[Аналитический отчёт](reports/analysis.md) · [Результаты проверок](reports/after.md) · [Запуски GitHub Actions](https://github.com/kAmAZ07/testing_6_static-CI/actions/workflows/static-analysis.yml)

## Как запустить

Нужны Python 3.12, Java 21 в PATH и свободный порт 7000. В PowerShell из корня проекта выполните

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python scripts/checks.py
python scripts/review_tests.py
```

В Linux первые две команды замените на `python3.12 -m venv .venv` и `source .venv/bin/activate`.

Для запуска только тестов достаточно `pytest -q`. По умолчанию сервер работает с временной базой. Если задать `SERVER_URL`, тесты будут регистрировать пользователей и менять баланс на указанном сервере.

## Где посмотреть результаты

`checks.py` записывает вывод шести анализаторов и pytest в `static-analysis.md`. Скрипт `review_tests.py` запускает Vulture и Bandit для тестов, сохраняет вывод в `test-audit.md` и сверяет замечания с [разобранным списком](reports/tests-after.md).

В GitHub Actions оба файла можно скачать со страницы запуска в разделе Artifacts. Архив называется `static-analysis`.
