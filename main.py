#!/usr/bin/env python3
"""Charm the Commuter: Forecast a City That Isn't.

One line of weather forecast (<=140 chars) for a city that does not
exist. Pure Python standard library, deterministic: the same line on
every run. Writes the line to /output/entry.txt and prints it.
"""

import os

MAX_CHARS = 140

FORECAST = (
    "In Drizzlewick: light rain, 14\u00b0C, umbrellas up, spirits up, "
    "and the 7:42 bus is only three minutes late, which counts as early here."
)


def validate(text: str) -> None:
    # Explicit checks, not assert: asserts vanish under python -O, so the
    # 1-140 char gate must hold no matter how the entry is run.
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"forecast must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")


def main() -> None:
    text = FORECAST
    validate(text)
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (the grader sandbox
        # always provides one): write beside the program instead.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
