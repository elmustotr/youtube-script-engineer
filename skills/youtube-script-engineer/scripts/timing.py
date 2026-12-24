#!/usr/bin/env python3
"""Estimate timestamps for a narration script and flag hard-to-speak sentences.

Usage: python timing.py script.txt [--wpm 150] [--max-words 20]
       python timing.py script.txt --cpm 300      (Chinese, Japanese, Thai)

Lines that are only a [note], a (note) or a # heading are not counted as speech.
"""
import argparse
import re
import sys


def narration(text):
    """Drop headings and bracketed production notes."""
    text = re.sub(r"^\s*#.*$", "", text, flags=re.M)
    text = re.sub(r"\[[^\]]*\]", "", text)
    return re.sub(r"^\s*\([^)]*\)\s*$", "", text, flags=re.M)


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    # Split after . ! ? … when a new sentence follows, not after "Dr." or "U.S."
    parts = re.split(r"(?<=[.!?…])[\"”’')]*\s+(?=[\"“‘'(¿¡]*[^\W\d_a-zß-öø-ÿ]|\d)|(?<=[。！？])", text)
    out = []
    for part in filter(None, (p.strip() for p in parts if p)):
        if out and re.search(r"\b(?:Dr|Mr|Mrs|Ms|St|vs|No|[A-Z])\.$", out[-1]):
            out[-1] += " " + part
        else:
            out.append(part)
    return out


def clock(seconds):
    return f"{int(seconds) // 60}:{int(seconds) % 60:02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script")
    ap.add_argument("--wpm", type=float, default=150, help="words per minute")
    ap.add_argument("--cpm", type=float, help="characters per minute; replaces --wpm")
    ap.add_argument("--max-words", type=int, default=20, help="flag longer sentences")
    a = ap.parse_args()
    if a.wpm <= 0 or (a.cpm is not None and a.cpm <= 0):
        ap.error("speed must be above 0")
    sys.stdout.reconfigure(encoding="utf-8")

    with open(a.script, encoding="utf-8-sig") as f:
        items = sentences(narration(f.read()))
    if not items:
        sys.exit("No narration found.")

    t, total, long_ones, stacked = 0.0, 0, [], []
    print("Start  Words  Sentence")
    for s in items:
        words = len(s.split())
        size = len(re.sub(r"\s", "", s)) if a.cpm else words
        flags = ""
        if not a.cpm and words > a.max_words:
            long_ones.append(clock(t)); flags += " [LONG]"
        # "January 15, 1919" counts as one figure
        if len(re.findall(r"\d[\d.,:]*", re.sub(r"\b\d{1,2}, (?=\d{4}\b)", "", s))) >= 3:
            stacked.append(clock(t)); flags += " [NUMBERS]"
        print(f"{clock(t):>5}  {words:>5}  {s}{flags}")
        total += size
        t += size / (a.cpm or a.wpm) * 60
    unit = "characters" if a.cpm else "words"
    print(f"\nTotal: {total} {unit}, {len(items)} sentences, ~{clock(t)} at {a.cpm or a.wpm:g} {unit}/min")
    if not a.cpm:
        print(f"Over {a.max_words} words: {', '.join(long_ones) or 'none'}")
    print(f"Three or more figures: {', '.join(stacked) or 'none'} (numbers written as words are not counted)")


if __name__ == "__main__":
    main()
