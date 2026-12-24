# Output templates

Contents: Full audit (A-N) · Quick audit · Analytics addition · Script comparison

## Full audit

Use these sections, in this order. Translate headings if the report is not in English, but keep the letters. Heading levels in the report: `##` for sections A to N, `###` for the ten categories, `####` for criteria.

```
# Script audit: [title or working title]

Format: … · Viewer source: … · Runtime: ~… at … wpm · Supplied: … · Missing: …
(mark assumptions with "assumed")
```

### A. Executive Summary

- **Overall score:** X/100 (reading), based on N of 100 criteria. Add once: "Measures script quality against the checklist. It does not predict views."
- **Biggest strengths:** two or three, each with a quote. Fewer if there are fewer.
- **Biggest weaknesses:** two or three, each with a quote and its effect on the viewer.
- **Three most important improvements:** ordered, each something the creator can do today.
- **Estimated content quality:** two or three sentences on idea, telling and evidence, judged separately. A strong idea told badly needs a different fix from a weak idea told well.

### B. Title and Thumbnail Analysis

Title, thumbnail concept, curiosity gap and content promise, each with a verdict and reason. Then a line stating the promise and the timestamp where it is addressed and where it is paid off. Offer three title and thumbnail pairs that the final script can keep. If one was not supplied, say so and offer concepts only.

### C. First 30 Seconds Analysis

`Time | Sentence (exact) | What it does for the viewer | Problem | Change`, one row per sentence, none skipped. Then three hook options and which one you chose. For Shorts: first 3 seconds and opening.

### D. Complete 100-Point Audit

One heading per category, exactly as in the checklist, then one entry per criterion:

```
### CATEGORY 2 — FIRST 30 SECONDS

#### 11. Do you get straight to the subject without unnecessary greetings or introductions?
**FAIL** · Critical
> "Hello everyone and welcome back to the channel."

- **Why:** The first three seconds carry no information about the subject.
- **Fix:** Delete it and open on "…".
```

- Line 1: number and original criterion. In another language, give a faithful translation and run the scoring script with `--translated`.
- Line 2: `**PASS**`, `**PARTIAL**`, `**FAIL**`, `**N/A (not applicable)**` or `**N/A (not supplied)**`, then ` · ` and the priority.
- Line 3: evidence, as described in `methodology.md` section 1, then a blank line. Leave it out for N/A.
- **Why:** the problem and its effect. For PASS, why the quote meets the test. For N/A, what is missing or why it cannot apply.
- **Fix:** the specific change, with replacement wording where possible. For PASS, "None needed", or what to protect when editing. For N/A (not supplied), what to send or check.

Keep PASS and N/A entries to one short line per field. Spend the words on FAIL and PARTIAL.

### E. Category Scorecard

Paste the table from `score_audit.py`, then one sentence on the pattern. Do not call a category strong or weak if only a few of its criteria were scored.

### F. Audience Retention Analysis

"Script-based prediction, not YouTube Analytics data."
`~Time | Excerpt | Why viewers may leave | Risk | Fix`, in time order. Then the pacing map.

### G. Storytelling Improvements

The current structure in one line per beat, the proposed structure in the same form, and the loop table: `Question opened | Opened at | Answered at`. Say which beats move and why.

### H. Visual and Editing Plan

Scenes as in `visual-direction.md`.

### I. Voiceover Improvements

As in `rewriting-and-voiceover.md`.

### J. Fact-Checking Report

Say which research tools were used. Then the claim table and a list of missing sources.

### K. YouTube Policy and Monetization Risk

Say whether current policy pages were opened. Then the risk table. If nothing was found, say what was checked.

### L. Original vs Improved Script

`Original | Improved | Why it is better`. The important changes only, including cuts (Improved: "cut").

### M. Final Optimized Script

The whole script, clean, with timestamps per section and no notes or brackets inside the narration. Anything the creator must confirm goes in a short list below it.

### N. Final Production Checklist

`- [ ]` items in four groups: before recording, edit, upload, after publishing. Make them specific to this video, include every N/A (not supplied) item with a High or Critical priority, and include criteria 97-100 as the after-publishing group.

## Quick audit

```
# Quick audit: [title]

**Verdict:** two sentences. The main strength and the main thing holding it back.
**Not reviewed:** material that was missing.

## Biggest problems
1. **[Problem]** (~time, criterion no.) "excerpt". Why it costs viewers. Replacement: "…"
   (three to five, ordered by effect)

## New opening
The rewritten first 30 seconds (Shorts: first 5 seconds).

## Check before publishing
Risky facts and policy points only.
```

## Analytics addition

Put this first in section F, above any script-based prediction:

`Time | What the data shows | Line and visual at that moment | Likely cause (hypothesis) | Fix for this video | Lesson for the next`

If the video is already published, separate what can still be changed (title, thumbnail, trimming, end screen, pinned comment) from what is only useful for the next one.

## Script comparison

```
# Script comparison

| | Script 1 | Script 2 |
|---|---|---|
| Hook type and first line | | |
| Main story starts at | | |
| Open loops per minute | | |
| Midpoint turn | | |
| Ending | | |
| Performance data (if supplied) | | |

## Patterns that help      (each with quotes from at least two scripts)
## Patterns that hurt
## Rules for the next script      (three to five, specific to this channel)
```
