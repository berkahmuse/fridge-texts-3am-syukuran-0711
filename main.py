#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line a fridge would text its owner.

Angle: the midnight betrayal, witnessed from inside. The fridge is
holding aspirational groceries bought for a better version of its owner —
a person who never shows up at 3am — while the delivery fries, ordered
past a full fridge, always do.

Why this construction, in three beats:
1. "i'm holding groceries for a better version of you" — the fridge as
   burdened witness; slightly needy, oddly observant, instantly
   relatable to anyone who has ever shopped aspirationally.
2. "he never shows up at 3am" — the better self personified and absent
   exactly when it matters; plants the verb the punchline reuses.
3. "the delivery fries do" — the betrayal lands last, in four words,
   parallel to beat 2 ("shows up" / "do"), so the joke closes tight
   without ever explaining itself.

Voice: natural lowercase SMS, dry rather than zany. No brand names, no
exclamation, no setup the reader has to decode — the whole scene
(full fridge, untouched good intentions, 3am delivery) is one most
people have lived from the owner's side.
"""

import os

ENTRY = (
    "i'm holding groceries for a better version of you. "
    "he never shows up at 3am. the delivery fries do."
)


def validate_entry(entry: str) -> None:
    """Fail closed on anything that is not exactly one clean text line."""
    assert isinstance(entry, str) and entry, "entry must be a non-empty string"
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert "\t" not in entry, "entry must not contain tabs"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert "  " not in entry, "entry must not contain double spaces"
    assert all(ch.isprintable() for ch in entry), "entry must be printable text"
    assert entry.encode("utf-8").decode("utf-8") == entry, "entry must round-trip as UTF-8"


def main() -> None:
    validate_entry(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read back and verify byte-for-byte: one UTF-8 line + trailing newline.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == (ENTRY + "\n").encode("utf-8"), "written file mismatch"
    assert written.count(b"\n") == 1 and written.endswith(b"\n")

    print(ENTRY)
    print(f"{len(ENTRY)} chars")


if __name__ == "__main__":
    main()
