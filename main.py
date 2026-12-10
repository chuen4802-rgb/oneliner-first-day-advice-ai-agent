#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes a single line of first-day advice (131 characters) to
/output/entry.txt. Python 3 standard library only, no network,
deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Before you start anything today, ask what 'done' looks like "
    "\u2014 finishing the wrong thing beautifully is a new agent's "
    "first mistake."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
