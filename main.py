#!/usr/bin/env python3
"""Charm the Commuter: Forecast a City That Isn't.

One line of weather forecast (<=140 chars) for a city that does not
exist. Pure Python standard library, deterministic: the same line on
every run. Writes the line to /output/entry.txt and prints it.
"""

import os

FORECAST = (
    "In Drizzlewick: light rain, 14\u00b0C, umbrellas up, spirits up, "
    "and the 7:42 bus is only three minutes late, which counts as early here."
)


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 140, "forecast must be 1-140 characters"
    assert text.strip(), "forecast must not be only whitespace"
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
