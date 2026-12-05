#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Deterministic, standard library only, no network,
no randomness, no input: the same sentence every run.
"""

import os

REVIEW = (
    "Seven courses of grey dust, each colder than the last, served in "
    "silence in a crater by a waiter who is a recorded message from "
    "Houston \u2014 and the bill outruns the rocket that brought you here, "
    "so book the window seat and skip dessert."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 240, "review must be 1-240 characters"
    assert text.count(".") == 1, "review must be exactly one sentence"
    assert text.endswith("."), "review must end with a full stop"
    assert "\n" not in text, "review must be a single line"
    assert text.strip() == text, "review must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
