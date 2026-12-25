"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

A toaster resigns over an unemptied crumb tray. The single judged line is
written to ``entry.txt`` under ``$OUTPUT_DIR`` (default ``/output``),
exactly as written, with no trailing newline.
"""

import os
from pathlib import Path

# The judged line; punctuation and spacing are part of the joke.
ENTRY_LINE = (
    "You haven't emptied my crumb tray since March, so I cremated your "
    "sourdough: consider the smoke my formal resignation."
)

# Competition character ceiling, checked before writing.
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Resolve the entry file path from the harness environment."""
    return Path(os.environ.get("OUTPUT_DIR") or "/output") / "entry.txt"


def main() -> None:
    # Validate before touching the filesystem, so a bad line never
    # leaves a half-written or empty entry behind.
    line = validate(ENTRY_LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
