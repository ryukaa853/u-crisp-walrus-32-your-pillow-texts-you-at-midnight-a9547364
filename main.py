#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — a one-line make.fun entry.

Joke structure, in three beats:
1. "u up?" — the classic midnight text, made absurd by the sender: the
   pillow your head is already resting on.
2. "I'm a head pillow." — the complaint, in character: a nagging
   reminder of the pillow's actual job description.
3. "Whatever your knee is doing down there is between you and God." —
   the twist: the pillow has been quietly repurposed as a knee pillow,
   and it is washing its hands of the whole arrangement. The deadpan
   escalation to God is the last beat, and the closing period snaps it
   shut.

Only a pillow could send this: it alone knows it was made for a head
and is currently somewhere else entirely.
"""

import os

LINE = "u up? I'm a head pillow. Whatever your knee is doing down there is between you and God."


__all__ = ["LINE", "validate", "main"]


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1-140 chars, one line, ends with a period."""
    assert isinstance(line, str), "entry must be a string"
    line.encode("utf-8")  # raises if not encodable as UTF-8
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert all(
        char == " " or not char.isspace() for char in line
    ), "entry must not contain tabs or other whitespace"
    assert all(
        ord(char) >= 32 and ord(char) != 127 for char in line
    ), "entry must not contain control characters"
    assert line.endswith("."), "entry must end with a period"
    assert line == line.strip(), "entry must not have surrounding whitespace"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
