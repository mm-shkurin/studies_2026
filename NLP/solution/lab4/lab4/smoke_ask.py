"""CLI smoke: one question through the full RAG pipeline."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from lab4.pipeline import answer


def main() -> None:
    q = " ".join(sys.argv[1:]).strip() or "Какова форма правления в Российской Федерации?"
    result = answer(q)
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    out = Path(__file__).resolve().parent.parent / "last_smoke.json"
    out.write_text(payload, encoding="utf-8")
    # Windows consoles may be cp1251 — avoid crash on exotic LLM tokens
    sys.stdout.buffer.write((payload + "\n").encode("utf-8", errors="replace"))
    print(f"\n[saved {out}]", file=sys.stderr)


if __name__ == "__main__":
    main()
