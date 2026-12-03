#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

One sales line, written to /output/entry.txt for the judge.

The line: a flashlight sold to a firefly — the buyer who already glows.
Played dead straight, priced like a real offer, with the laugh landing in
the last few words: the firefly's own glow is on backorder, so it needs a
backup light. An unexpected pair (not the comb and the bald man retold),
every word earning its place.
"""

import os

LINE = "Flashlight, $8 - for the firefly whose glow is on backorder."


def main():
    # Enforce the bounty gate (1-199 characters, one line, not only
    # whitespace, plain ASCII so it renders anywhere) before writing.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    assert LINE.isascii(), "line must be ASCII-only"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
