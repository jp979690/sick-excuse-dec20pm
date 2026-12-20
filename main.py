#!/usr/bin/env python3
"""Emit the one-line sick-day excuse to /output/entry.txt."""
from pathlib import Path

EXCUSE = (
    "I can't come in: my voice has filed for divorce from my body, and "
    "my blanket is the only witness willing to testify I look this bad."
)
LIMIT = 160


def entry_text() -> str:
    """Validate the excuse and return it with a trailing newline.

    The judge reads exactly this file, so the excuse stands alone with
    no setup and no apology after it.
    """
    if "\n" in EXCUSE:
        raise ValueError("the excuse has to land in a single line")
    if len(EXCUSE) + 1 > LIMIT:
        raise ValueError("the excuse runs past the character gate")
    return EXCUSE + "\n"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
