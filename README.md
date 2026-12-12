# Статический анализ и CI · ДЗ 6

[![Static analysis and tests](https://github.com/kAmAZ07/testing_6_static-CI/actions/workflows/static-analysis.yml/badge.svg)](https://github.com/kAmAZ07/testing_6_static-CI/actions/workflows/static-analysis.yml)

Python-клиент для учебного Java-сервера. Набор из 91 сценария проверяет авторизацию, сессии, баланс, обработку ответов и сетевые ошибки. Три системных теста запускают сервер из каталога `server/`.

## Отчёты

- [Разбор результатов и обоснование изменений](reports/analysis.md)
- [До исправлений](reports/before.md) · [После восстановления отступа](reports/indent.md) · [Итоговый локальный запуск](reports/after.md)
- [Анализ тестов до](reports/tests-before.md) · [после](reports/tests-after.md)
- После обязательной цепочки команда `python scripts/review_tests.py` сверяет дополнительные замечания с разобранным журналом. Результат `test-audit.md` также входит в артефакт.
- [GitHub Actions](https://github.com/kAmAZ07/testing_6_static-CI/actions/workflows/static-analysis.yml) публикует вывод в Summary каждого запуска и в артефакте `static-analysis` с файлом `static-analysis.md`.

## Локальный запуск

Нужны Python 3.12, Java 21 в PATH и свободный порт 7000. Из корня проекта в PowerShell выполните

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python scripts/checks.py
```

В Linux создайте окружение через `python3.12 -m venv .venv` и активируйте его командой `source .venv/bin/activate`. Остальные команды совпадают.

По умолчанию тесты создают временную базу. Переменную `SERVER_URL` следует задавать только для отдельного тестового сервера, на котором допустимы регистрация пользователей и изменение баланса.

Для отдельного анализа тестов выполните `python scripts/checks.py --audit --output reports/tests-after.md`. Команда сохраняет оба вывода и возвращает ненулевой код при замечаниях. Причины срабатываний разобраны в отчёте. Режим `--baseline` нужен для диагностики исходной версии. В основной цепочке CI оба параметра отсутствуют.
