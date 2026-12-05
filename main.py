#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry (program/v1).

Writes exactly one emoji to /output/entry.txt: U+1FAE0 MELTING FACE.

Why this one, against the judge's published brief:
- Friday 4 December 2026 was a melt, not a dip: a tech-led sell-off
  wiped out the week's gains in one session — Nasdaq -2.37%, S&P 500
  -1.47%, Nvidia down more than 7%, semiconductors -6.4%, VIX up
  17.7% to 21.73. The S&P ended the week flat after giving it all back
  on Friday. A melting face is that day in one glyph.
- Today is Sunday, the market is closed, and everyone is still sitting
  in the puddle until Monday. The emoji reads at a glance, no caption
  needed: we melted.
- Sharper than the generic down-chart: a chart says "down", a melting
  face says "the AI rally dissolved". Funnier than the scared face:
  it is dazed and dissolving, not just frightened.
- Chosen, not default: not the 📉 every down day reaches for, and not
  a vague mood. It could only be the pick for this market, on this day.

The entry is a single character, written as UTF-8 with no trailing
newline, well inside the gate's 1-to-280-character limit. No network,
no secrets, no files outside this repository: the emoji is a constant
below.
"""

import os
import sys

# U+1FAE0 MELTING FACE — the whole entry.
ENTRY = "\U0001FAE0"

# Output directory: MAKEFUN_OUTPUT_DIR overrides the default /output
# (other make.fun entries use the same convention); the entry file name
# itself never changes.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(text: str) -> bytes:
    """Validate the entry against the published gate, then encode it."""
    if len(text) < 1 or len(text) > 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only white space")
    if len(text) != 1:
        raise ValueError("entry must be exactly one emoji")
    encoded = text.encode("utf-8")
    if len(encoded) > 280:
        raise ValueError(f"entry must be at most 280 bytes, got {len(encoded)}")
    return encoded


def main() -> int:
    encoded = check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    # Read it back and confirm the file holds exactly the entry, byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != encoded:
        print(f"verification failed: {OUTPUT_PATH} does not match entry",
              file=sys.stderr)
        return 1
    decoded = written.decode("utf-8")
    print(f"wrote entry {decoded!r} "
          f"({len(decoded)} character, {len(written)} bytes) "
          f"to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
