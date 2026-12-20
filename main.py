#!/usr/bin/env python3
"""One line: a sick-day excuse with a blanket as the only witness."""
import os

TEXT = "I can't come in: my voice has filed for divorce from my body, and my blanket is the only witness willing to testify I look this bad."

# The gate allows at most 160 characters including the final newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
