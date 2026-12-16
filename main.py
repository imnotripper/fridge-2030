#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fridge 2030 — make.fun entry.

Writes a one-line prediction about the world in 2030 to entry.txt
in $MAKEFUN_OUTPUT_DIR (default /output), validating the sealed
1-160 character gate. Standard library only.
"""

import os
from pathlib import Path

# Plausible headline, mundane sting: the smart fridge ordering milk
# is believable 2030; the twist is that the same appliance is also
# the only witness to the 2 a.m. cake. Specific time, family-safe,
# no brands, no links.
ENTRY = (
    "By 2030, my fridge will order the milk itself — then quietly "
    "judge me for the cake it watched me eat at 2 a.m."
)
MAX_CHARS = 160  # sealed gate limit for this bounty


def validate(text: str) -> None:
    """Enforce the sealed gate: one line, 1-160 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http" in text.lower() or "www." in text.lower():
        raise ValueError("entry must contain no links")
    if "  " in text or any(ord(c) < 32 for c in text):
        raise ValueError("entry must be clean single-spaced text")


def main() -> None:
    """Validate, write entry.txt, and verify it round-trips."""
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
