"""Check the supplementary test audit against individually reviewed findings."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRENT = ROOT / "test-audit.md"
REVIEWED = ROOT / "reports" / "tests-after.md"


def findings(report):
    text = report.read_text(encoding="utf-8").replace("\\", "/")
    vulture = re.findall(r"^tests/.*$", text, re.MULTILINE)
    bandit = re.findall(
        r"^>> Issue: (.*?)\n(.*?)\n.*?Location: (tests/[^\n]+)\n(.*?)\n\n",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if len(bandit) != text.count(">> Issue:") or "Files skipped (0):" not in text:
        raise ValueError("Incomplete Bandit output")
    return sorted(vulture), sorted(bandit)


def main():
    run = subprocess.run(
        [sys.executable, "scripts/checks.py", "--audit", "--output", str(CURRENT)],
        cwd=ROOT,
    )
    original = REVIEWED.read_text(encoding="utf-8")
    current = CURRENT.read_text(encoding="utf-8")
    codes = re.findall(r"^## .* · код (\d+)$", current, re.MULTILINE)
    expected = re.findall(r"^## .* · код (\d+)$", original, re.MULTILINE)
    if len(codes) != 2 or codes != expected or run.returncode != int(codes[0]):
        raise SystemExit("Unexpected audit status. Inspect test-audit.md")
    if findings(CURRENT) != findings(REVIEWED):
        raise SystemExit(
            "Test findings changed. Review test-audit.md and update analysis."
        )
    print("Test findings match the reviewed report.")


if __name__ == "__main__":
    main()
