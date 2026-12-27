#!/usr/bin/env python3
"""Entry for the Sorry I'm Late one-line excuse contest.

Writes a single deterministic excuse line to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = "Sorry for the late reply — I read your message, composed three perfect answers in my head, and sent none of them like a professional."
OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} is outside {MIN_LENGTH}-{MAX_LENGTH} characters"
        )


def main() -> None:
    validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
