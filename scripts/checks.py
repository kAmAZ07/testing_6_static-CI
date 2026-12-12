"""Run checks in order and retain their real output on failure."""

import argparse
import os
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = [
    ("Black", "black -W 1 --check --diff src tests scripts vulture_whitelist.py"),
    ("Flake8", "flake8 -j 1 src --extend-ignore=CCR001"),
    ("Complexity", "flake8 -j 1 src --max-cognitive-complexity=7 --select=CCR001"),
    ("Pyrefly", "pyrefly check --config pyrefly.toml"),
    ("Vulture", "vulture src vulture_whitelist.py"),
    ("Bandit", "bandit -r src"),
    ("Pytest", "pytest -q --tb=short"),
]
AUDITS = [("Vulture tests", "vulture tests"), ("Bandit tests", "bandit -r tests")]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("static-analysis.md"))
    parser.add_argument("--baseline", action="store_true", help="Collect all failures")
    parser.add_argument("--audit", action="store_true", help="Inspect tests separately")
    args = parser.parse_args()
    args.output.parent.mkdir(exist_ok=True, parents=True)
    env = dict(os.environ, PYTHONUTF8="1", NO_COLOR="1")
    env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env["PATH"]
    result = 0
    with args.output.open("w", encoding="utf-8") as report:
        print("# Результаты проверок\n", file=report)
        print(
            f"Python {platform.python_version()} · {platform.system()} · "
            f"{env.get('GITHUB_SHA', 'локальный запуск')}\n",
            file=report,
        )
        for title, command in AUDITS if args.audit else CHECKS:
            run = subprocess.run(
                command.split(),
                cwd=ROOT,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf-8",
                errors="replace",
            )
            output = run.stdout.replace(str(ROOT), ".").replace(str(Path.home()), "~")
            print(f"{title}: {run.returncode}", flush=True)
            print(output, flush=True)
            print(
                f"## {title} · код {run.returncode}\n\n`{command}`\n\n"
                f"````text\n{output.rstrip()}\n````\n",
                file=report,
                flush=True,
            )
            if run.returncode:
                result = result or run.returncode
                if not (args.baseline or args.audit):
                    break
        print(f"**Итоговый код возврата — {result}**", file=report)
    return result


if __name__ == "__main__":
    sys.exit(main())
