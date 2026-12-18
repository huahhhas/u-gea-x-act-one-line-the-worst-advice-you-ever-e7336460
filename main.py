#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1 to 140 characters, not only white space, one line.
"""
import os

ENTRY = (
    "Dad said, 'Never hire movers\u2014friends work for pizza.' "
    "The piano's still wedged in the stairwell, and so is the friendship."
)

MAX_CHARS = 140  # kit gate: one line, 1-140 characters


def validate(text: str) -> str:
    """Return the entry line, refusing anything outside the gate."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("entry is too short to land the punchline")
    if "'" not in text:
        raise ValueError("entry must quote the bad advice itself")
    if "wedged" not in text:
        raise ValueError("entry must name the damage the advice caused")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
