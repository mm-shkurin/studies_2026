#!/usr/bin/env python3
"""Грубый поиск опасных паттернов в коде MiniWiki."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
APP = ROOT / "app"

PATTERNS = [
    (re.compile(r"\beval\s*\("), "eval()"),
    (re.compile(r"\bexec\s*\("), "exec()"),
    (re.compile(r"text\s*\(\s*[f\"']"), "возможный сырой SQL через text()"),
    (re.compile(r"\|\s*safe\b"), "Jinja |safe — проверить источник HTML"),
    (re.compile(r"password\s*=\s*[\"'][^\"']+[\"']"), "пароль в коде"),
    (re.compile(r"SECRET_KEY\s*=\s*[\"'][^\"']+[\"']"), "секрет в коде"),
    (re.compile(r"secret_key\s*:\s*str\s*=\s*[\"'][^\"']+[\"']"), "дефолтный secret_key в коде"),
]


def main() -> int:
    hits = 0
    for path in APP.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        for i, line in enumerate(text.splitlines(), start=1):
            for regex, label in PATTERNS:
                if regex.search(line):
                    rel = path.relative_to(ROOT)
                    print(f"{rel}:{i}: {label}: {line.strip()}")
                    hits += 1
    for path in (APP / "web" / "templates").rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        for i, line in enumerate(text.splitlines(), start=1):
            if re.search(r"\|\s*safe\b", line):
                rel = path.relative_to(ROOT)
                print(f"{rel}:{i}: Jinja |safe — проверить источник HTML: {line.strip()}")
                hits += 1
    print(f"Всего совпадений: {hits}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
