#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes the brutally honest version of the restart popup to
/output/entry.txt: it admits the timing (40 unsaved tabs), admits the
snooze button is decorative, translates "5 minutes" into the real 23,
warns that one tab is not coming back, and offers two buttons that are
secretly the same button. Painful realism is the whole joke; every
clause is a thing the real popup knows and refuses to say out loud.
"""

import os

ENTRY = (
    "Restart required to install updates — yes, now, with 40 unsaved "
    "tabs open. 'Remind me later' is decorative, '5 minutes' means "
    "23, and one tab isn't coming back. [Now] [Sadly, now]"
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-199 chars, not only
    whitespace, a single line — plus the brief: it must read as the
    restart popup and name the 40 unsaved tabs."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    lowered = text.lower()
    for needle in ("restart required", "40 unsaved tabs"):
        if needle not in lowered:
            raise ValueError(f"popup line must include {needle!r}")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
