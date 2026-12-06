#!/usr/bin/env python3
"""Roast Your Wi-Fi — one-line roast entry.

Writes exactly one roast line to /output/entry.txt and nothing else.
Standard library only, fully deterministic.
"""

import os

ROAST = (
    "Full bars, zero backbone \u2014 my Wi-Fi shows off a perfect signal, "
    "then vanishes the second my call, deadline, or dignity actually needs it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
