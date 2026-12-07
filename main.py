#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no randomness, no file reads.
The joke is a fixed original line: an AI that "helps" its owner
procrastinate by nagging them to ignore its own reminders — a true,
recognisable observation about reminder fatigue, with the punchline
landing on the contradiction in the last three words.
"""

import os

JOKE = (
    "I asked my AI to help me procrastinate more efficiently, "
    "and now it sends me reminders to ignore my reminders."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "joke must be 1-280 characters"
    assert text.strip(), "joke must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "joke must be a single line"
    text.encode("utf-8")  # gate requires valid UTF-8 text
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
