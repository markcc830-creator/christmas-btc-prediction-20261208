#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: write the forecast to /output/entry.txt.

The entry is a short English Bitcoin outlook ending with a Christmas Day
price call. The text is fixed (797 characters, inside the gate's 1-800
range); this program's only job is to reproduce it byte for byte, so the
run is deterministic: no clock, no randomness, no network, no input.
"""

import os

TEXT = (
    "Bitcoin is ~$47,000 on Dec 8, after rebounding ~19% from its Dec 5 low "
    "of $40,833 to a Dec 7 high of $48,767, yet ~21% down on the week and 63% "
    "below its Oct 2025 high of $126,210. The Dec 2-5 slide from above $54,000 "
    "flushed leverage; the rebound has stalled at $47,200-$48,000, with "
    "$51,187 above, $46,200 support below. Christmas turns on two things: the "
    "Fed decision on Dec 10, the market's main near-term binary, and the "
    "quantum-resistant signature plan backed Dec 8 by BlackRock, Coinbase and "
    "Fidelity, which defuses the quantum fear behind the sell-off. Thin "
    "holiday liquidity amplifies the Fed move. Call: $50,000 on Christmas Day, "
    "range $44,000-$54,000, confidence 55%. Wrong if the Fed is hawkish and "
    "$46,200 breaks (then $41,000), or a dovish surprise and a $51,187 break "
    "opens $54,000."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    # Self-check: the gate is 1-800 chars; verify what was actually written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match the intended text"
    assert 1 <= len(written) <= 800, "entry.txt outside the 1-800 character gate"
    print(f"wrote /output/entry.txt ({len(written)} chars)")


if __name__ == "__main__":
    main()
