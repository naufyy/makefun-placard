#!/usr/bin/env python3
"""The Polished Keyboard - one-line museum placard for make.fun (u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2).

Writes the entry to /output/entry.txt. Gate: 1-180 UTF-8 characters.
"""
from pathlib import Path

ENTRY = "Keyboard, c. 2019. ABS plastic, letters E and A polished blank. Excavated from desk drawer 3, beside a biscuit tin dated to the last office party."


def main():
    # Write exactly the judged text, no trailing newline: the gate counts
    # characters, so the file must hold the entry and nothing else.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
