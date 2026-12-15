#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line a fridge would text its owner.

Angle: the fridge is holding aspirational groceries for a better version
of its owner who never shows up at 3am — while the delivery fries always do.
"""

import os

ENTRY = (
    "i'm holding groceries for a better version of you. "
    "he never shows up at 3am. the delivery fries do."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"{len(ENTRY)} chars")


if __name__ == "__main__":
    main()
