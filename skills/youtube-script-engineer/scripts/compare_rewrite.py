#!/usr/bin/env python3
"""List numbers and names that appear in the rewrite but not in the original.

Usage: python compare_rewrite.py original.txt final.txt

A hit is a prompt to check, not proof of an error: a corrected date is fine if a
source was checked. Numbers written as words are not detected, so read those yourself.
"""
import re
import sys


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return re.sub(r"^\s*#.*$|\[[^\]]*\]", "", f.read(), flags=re.M)


def numbers(text):
    return {n.strip(".,:") for n in re.findall(r"\d[\d.,:]*", text)}


def names(text):
    """Capitalised words that do not start a sentence."""
    found = set()
    for m in re.finditer(r"[^\W\d_][\w'’-]*", text):
        before = text[:m.start()].rstrip(" \"“‘'(")
        if m[0][0].isupper() and len(m[0]) > 1 and before and before[-1] not in ".!?…:\n":
            found.add(re.sub(r"['’]s$", "", m[0]))
    return found


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    old, new = read(sys.argv[1]), read(sys.argv[2])
    old_words = {re.sub(r"['’]s$", "", w).casefold() for w in re.findall(r"[^\W\d_][\w'’-]*", old)}
    new_numbers = sorted(numbers(new) - numbers(old))
    new_names = sorted(n for n in names(new) if n.casefold() not in old_words)
    print("Numbers only in the rewrite:", ", ".join(new_numbers) or "none")
    print("Names only in the rewrite:  ", ", ".join(new_names) or "none")
    print(f"Length: {len(old.split())} -> {len(new.split())} words")


if __name__ == "__main__":
    main()
