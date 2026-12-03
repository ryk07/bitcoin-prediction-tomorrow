#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry program (program/v1).

Writes one short forecast to /output/entry.txt: a definite Bitcoin price
in US dollars for the close of Sunday, December 6, 2026 (the day after
entries close on Dec 5), plus concrete reasoning grounded in the live
market as of Dec 3, 2026. Stdlib only; no network access at grade time —
the text below is fixed at build time from researched prices.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $52,750. "
    "Dec 3 fell $58,935 to $50,855 on record ETF outflows and the NSA "
    "warning, bounced to $54,400 and stalled under "
    "$55,000. No ETF flows over the weekend, the Fed decides Dec 9, "
    "so sellers drag it to the low; above $56,000 proves this "
    "wrong."
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
