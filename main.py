#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt (UTF-8, 1-280 chars, per the kit gate).
Pure standard library only; no network.
"""

import os

LINE = (
    "Next week an AI agent will offer to pay for Bitcoin in exposure, "
    "then get blocked by every exchange on Earth."
)


def main() -> None:
    # Gate guard: the sealed scorer requires 1-280 characters.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 char gate"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
