#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only white space, one line.
"""
import os

ENTRY = (
    "My brother said 'cut your own hair, barbers are a scam'; "
    "my wedding photos feature a man who lost a fight with a lawnmower."
)


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
