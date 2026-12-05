#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one tight BTC price call to /output/entry.txt.

Python 3 standard library only. No network access. Fully deterministic.
The call is based on the market at build time (2026-12-05 ~09:48 WIB):
Bitcoin at $43,573, down ~16% in 24h after dropping below $46,000.
"""

import os

CALL = (
    "BTC flushes to $40,000 by Monday as forced selling exhausts, "
    "then reclaims $45,000 by Wednesday as spot buyers defend "
    "the capitulation wick."
)


def main() -> None:
    text = CALL.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
