#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line for a crypto wallet's week ahead to
/output/entry.txt: a single line of plain text, at most 20 words,
1-140 characters.
"""

import os

HOROSCOPE = (
    # Premise + turn in one breath: it holds through the crash, then
    # panic-sells the recovery and reframes the mistake as discipline —
    # the most painfully recognisable degen week there is.
    # 15 words, 96 characters — small text wins an exact tie on judge
    # win rate, so every word earns its place.
    "Your wallet will hold through the crash, panic-sell the recovery, "
    "then explain it as discipline."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main():
    words = HOROSCOPE.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)}"
    assert 1 <= len(HOROSCOPE) <= MAX_CHARS, f"char count {len(HOROSCOPE)}"
    assert "\n" not in HOROSCOPE, "must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    print(HOROSCOPE)


if __name__ == "__main__":
    main()
