#!/usr/bin/env python3
"""Validate section D of an audit report and calculate the scorecard.

Usage: python score_audit.py report.md [--script script.txt] [--translated]

Checks that criteria 1-100 each appear once, in order, with the original wording,
a valid status and priority, evidence, and Why/Fix lines. With --script, checks
that quoted excerpts really occur in the script. Exit code 1 if anything is wrong.
"""
import argparse
import re
import sys
from pathlib import Path

CHECKLIST = Path(__file__).resolve().parent.parent / "references" / "checklist.md"
POINTS = {"PASS": 1.0, "PARTIAL": 0.5, "FAIL": 0.0}
NA = ("N/A (not applicable)", "N/A (not supplied)")
PRIORITIES = "Critical|High|Medium|Low"
BANDS = [(90, "Excellent"), (80, "Strong"), (70, "Good, but needs improvement"),
         (60, "Weak"), (0, "Requires substantial revision")]


def load_checklist():
    text = CHECKLIST.read_text(encoding="utf-8")
    criteria = {int(n): c for n, c in re.findall(r"^\| (\d+) \| (.+?) \|", text, re.M)}
    categories = re.findall(r"^## CATEGORY \d+ — (.+)$", text, re.M)
    return criteria, categories


def norm(s):
    s = s.translate(str.maketrans({"“": '"', "”": '"', "‘": "'", "’": "'", "–": "-", "—": "-"}))
    return re.sub(r"\s+", " ", s).strip().casefold()


def score(statuses):
    applicable = [s for s in statuses if s in POINTS]
    earned = sum(POINTS[s] for s in applicable)
    pct = int(earned / len(applicable) * 1000 + 0.5) / 10 if applicable else None
    return earned, len(applicable), pct


def excerpt_missing(evidence, script):
    """Return the quoted pieces that are not in the script."""
    quoted = norm(evidence)
    first, last = quoted.find('"'), quoted.rfind('"')
    if first == last:
        return ["no quoted text"]
    # Pieces may be joined as `a … b` or `"a" … "b"`.
    pieces = [p.strip(' "') for p in re.split(r"…|\.\.\.", quoted[first:last + 1])]
    return [p for p in pieces if p and p not in script]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report")
    ap.add_argument("--script", help="original script, to check the excerpts")
    ap.add_argument("--translated", action="store_true", help="criteria are translated; skip the wording check")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    criteria, categories = load_checklist()
    report = Path(a.report).read_text(encoding="utf-8-sig")
    script = norm(Path(a.script).read_text(encoding="utf-8-sig")) if a.script else None

    problems, status = [], {}
    heads = list(re.finditer(r"^#### (\d+)\. (.+?)\s*$", report, re.M))
    order = [int(h[1]) for h in heads]
    if order != sorted(order):
        problems.append("Criteria are not in order 1-100.")
    for i, h in enumerate(heads):
        n = int(h[1])
        end = heads[i + 1].start() if i + 1 < len(heads) else len(report)
        body = re.split(r"^#{1,3} ", report[h.end():end], maxsplit=1, flags=re.M)[0]
        if n not in criteria:
            problems.append(f"{n}: no such criterion.")
            continue
        if n in status:
            problems.append(f"{n}: appears more than once.")
            continue
        if not a.translated and h[2] != criteria[n]:
            problems.append(f"{n}: wording differs from the checklist.")
        m = re.search(rf"^\*\*(PASS|PARTIAL|FAIL|N/A \(not applicable\)|N/A \(not supplied\))\*\* · ({PRIORITIES})\s*$",
                      body, re.M)
        if not m:
            problems.append(f"{n}: no valid status and priority line.")
            continue
        status[n] = m[1]
        if len(re.findall(r"^(?:- )?\*\*[^*]+\*\* *\S", body[m.end():], re.M)) < 2:
            problems.append(f"{n}: needs a Why line and a Fix line.")
        if m[1] in NA:
            continue
        evidence = [e.strip() for e in re.findall(r"^> ?(.+)$", body, re.M)]
        if not evidence:
            problems.append(f"{n}: {m[1]} without evidence.")
        for e in evidence:
            if e.startswith("[absent]"):
                if m[1] == "PASS":
                    problems.append(f"{n}: PASS cannot rest on [absent].")
            elif not re.match(r"\[(title|thumbnail|analytics|creator|source)\]", e) and script is not None:
                for piece in excerpt_missing(e, script):
                    problems.append(f"{n}: not found in the script: {piece}")
    missing = [n for n in criteria if n not in order]
    if missing:
        problems.append(f"Missing criteria: {', '.join(map(str, missing))}")

    if problems:
        print("PROBLEMS\n" + "\n".join(f"- {p}" for p in problems) + "\n")
    else:
        print(f"All {len(status)} criteria present and valid."
              + ("" if a.script else " Excerpts were not checked (no --script)."))

    vals = list(status.values())
    earned, applicable, pct = score(vals)
    count = {s: vals.count(s) for s in (*POINTS, *NA)}
    if problems:
        print("The scores below are provisional until the problems are fixed.")
    if pct is None:
        sys.exit("Nothing to score.")
    band = next(name for low, name in BANDS if pct >= low)
    print(f"""
**Overall score: {pct:g}/100 ({band})**, based on {applicable} of 100 criteria

- Applicable criteria: {applicable}
- PASS: {count['PASS']} · PARTIAL: {count['PARTIAL']} · FAIL: {count['FAIL']}
- N/A: {count[NA[0]] + count[NA[1]]} (not applicable: {count[NA[0]]}, not supplied: {count[NA[1]]})
- Earned points: {earned:g} / {applicable}

| # | Category | PASS | PARTIAL | FAIL | N/A | Score |
|---|---|---|---|---|---|---|""")
    for i, name in enumerate(categories):
        vs = [status[n] for n in range(i * 10 + 1, i * 10 + 11) if n in status]
        _, scored, p = score(vs)
        shown = "not scored" if p is None else f"{p:g}%"
        if 0 < scored < 5:
            shown += f" (only {scored} scored)"
        na = sum(v in NA for v in vs)
        print(f"| {i + 1} | {name.capitalize().replace('youtube', 'YouTube')} | {vs.count('PASS')} | "
              f"{vs.count('PARTIAL')} | {vs.count('FAIL')} | {na} | {shown} |")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
