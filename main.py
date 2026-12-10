"""Write the fixed AI Confession Booth entry to the requested output directory."""

import os
from pathlib import Path


ENTRY_TEXT = (
    # Setup: confidence does not improve the answer.
    "I confess that when you ask if I'm sure, I don't get braver or smarter — "
    # Punchline: only the presentation changes.
    "I just reread my own sentence in a sterner font."
)


# The em dash occupies one character but three UTF-8 bytes.
EXPECTED_CHARACTER_COUNT = 121
EXPECTED_UTF8_BYTE_COUNT = 123


def validate_confession(text: str) -> bytes:
    """Reject malformed entries before any output file is written."""
    if not text or not text.strip():
        raise ValueError("The confession must not be empty.")
    if text != text.strip():
        raise ValueError("The confession must not have surrounding whitespace.")
    if text.splitlines() != [text]:
        raise ValueError("The confession must be a single line.")
    if not text.endswith(".") or sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("The confession must have exactly one final sentence terminator.")
    encoded = text.encode("utf-8")
    if (
        len(text) != EXPECTED_CHARACTER_COUNT
        or len(encoded) != EXPECTED_UTF8_BYTE_COUNT
    ):
        raise ValueError("The confession must be 121 characters and 123 UTF-8 bytes.")
    return encoded


def main() -> None:
    payload = validate_confession(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
