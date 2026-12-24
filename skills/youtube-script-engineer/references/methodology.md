# Analysis methodology

Contents: 1. Evidence and status · 2. Priority · 3. Scoring · 4. Timing · 5. Retention analysis · 6. Shorts · 7. Real analytics · 8. Several scripts

## 1. Evidence and status

| Status | Use when |
|---|---|
| PASS | The test is met and you can quote the passage that shows it |
| PARTIAL | Met in one place and missed in another, or met weakly |
| FAIL | Not met |
| N/A (not applicable) | The criterion cannot apply to this video |
| N/A (not supplied) | It applies, but the material needed to judge it is missing |

Both N/A types leave the denominator. They are kept apart because "not supplied" is a gap the creator can close, and a high score built on few criteria should look like one.

**Evidence line.** Every PASS, PARTIAL and FAIL carries one, starting with `>`:

- `> "exact words from the script"`. Copy them, do not paraphrase. Join two passages with ` … ` in the order they appear.
- `> [title] "…"`, `> [thumbnail] …`, `> [analytics] …`, `> [creator] …`, `> [source] …` for other supplied or checked material.
- `> [absent] …` for FAIL or PARTIAL when the problem is that something is missing. Say what you looked for and where.

A PASS never uses `[absent]`. For criteria phrased as "do you avoid…", quote the passage that comes closest to breaking the rule and say why it does not. This stops easy passes on lines nobody checked.

**Similar criteria.** Some criteria overlap (17 and 19, 24 and 33, 71 and 3). Judge each on its own wording. The same passage may be quoted twice, but the reason must fit the criterion at hand.

**When torn between two statuses,** take the lower one and state what would raise it.

## 2. Priority

Every criterion gets one. It says how much acting on it matters for this video.

| Priority | Meaning |
|---|---|
| Critical | Breaks the title's promise, loses viewers in the opening, states something false, or creates a policy or legal risk |
| High | Likely to cost viewers in a whole section, or weakens trust in a main claim |
| Medium | Noticeable, but limited to a passage |
| Low | Polish, or nothing to do |

PASS and N/A (not applicable) are normally Low. For N/A (not supplied), rate how much the missing material matters.

Do not call everything Critical. If more than about ten criteria are, rank again: the creator needs to know where to start.

## 3. Scoring

PASS = 1, PARTIAL = 0.5, FAIL = 0, N/A excluded.
Overall score = earned points / applicable criteria × 100. Category scores use the same formula. A category with no applicable criteria shows "not scored", never 0 or 100.

| Score | Reading |
|---|---|
| 90-100 | Excellent |
| 80-89 | Strong |
| 70-79 | Good, but needs improvement |
| 60-69 | Weak |
| Below 60 | Requires substantial revision |

Always show the number of criteria scored beside the score. The score measures script quality against this checklist. It does not predict views, CTR or recommendations; say so once in the report.

`scripts/score_audit.py` calculates all of this. Without code execution, list the statuses per category, count them, and check that the four counts add up to 100.

## 4. Timing

Run `scripts/timing.py` on the script, or estimate by hand: words / words per minute × 60. Defaults: English narration 150 wpm, slow documentary 130, energetic Shorts 170-180, Turkish and other agglutinative languages about 115-125. For Chinese, Japanese or Thai use characters per minute.

If the creator gave timestamps or a runtime, use those and derive the speed from them. Mark estimates with `~`, and say once which speed was used.

## 5. Retention analysis

Walk through the script in time order. At each point ask what the viewer is waiting for. If the answer is "nothing", that is a drop-off risk. Look for:

| Problem | Sign in the script |
|---|---|
| Weak opening line | Greeting, definition, date-first or scene-setting with no question |
| Slow section | Over about 45 s with no new fact, turn or question |
| Repetition | A sentence that restates an earlier one |
| Unneeded background | Facts that no later line depends on |
| Predictable telling | The outcome is given away, or the viewer could write the next line |
| Missing curiosity loop | A section closes with nothing left open |
| Weak transition | "Now let's talk about", "another thing is", or no link at all |
| Likely exit point | The title's question is answered, a story ends, a list drags, a sponsor or CTA arrives |
| No emotional or informational value | Removing the section would change nothing |

For each risk give timestamp, excerpt, cause, risk level (high, medium, low) and fix.

**Raising anticipation honestly.** Good tools: ask the question before giving the fact; show the effect before the cause; plant a detail that pays off later; let the viewer guess; delay an answer only while adding evidence. Every loop opened has to be closed in the video. Do not promise a reveal that the script lacks, or present the ordinary as a scandal. Viewers who feel tricked leave and do not return, so it also fails as a retention tactic.

**Long-form pacing.** Also give a map of the whole video: setup, escalation, midpoint turn, answer, exit. Say how much of the runtime each takes and where the energy stays flat.

Label this section "Script-based prediction, not YouTube Analytics data". Do not give predicted retention percentages: a script cannot support them.

## 6. Shorts

Treat a video as a Short if the creator says so, or if it is vertical and up to 3 minutes. If only the length suggests it, say you assumed it. All 100 criteria still appear, with these changes:

| Criteria | Change |
|---|---|
| 2, 6 | N/A (not supplied) or (not applicable) unless a cover frame or thumbnail is planned. Judge the first frame under 12 instead |
| 4, 11-20 | "30 seconds" becomes the first 3 s, "15 seconds" becomes about 5 s |
| 7-9 | Default to feed viewing (treat as homepage) unless the creator targets search |
| 24, 33 | One turn anywhere after the first third is enough |
| 31 | A new fact, image or turn every 3 to 5 s |
| 32 | Apply to the second half |
| 47, 95 | N/A (not applicable) unless the script has a list or a mention |
| 65 | Visual change every 2 to 3 s |
| 93, 94 | One related video, or an ending that loops cleanly into the first line |
| 97-100 | With analytics, look at swipe-away in the first seconds and at replays |

Section C of the report becomes "First 3 seconds and opening". Do not pad a Short to fit long-form criteria.

## 7. Real analytics

When retention data is supplied, it outranks the script-based prediction.

1. List what was supplied (graph, average view duration, CTR, traffic sources) and what was not. Read values off a screenshot as approximate.
2. Map each drop, dip, plateau and spike to the narration line and visual at that time.
3. Give a cause as a hypothesis with its evidence. One graph shows where viewers left, not why.
4. Judge 97-100 from the data, and correct any script prediction it contradicts.
5. Keep measured facts and your interpretation in separate columns.

Do not quote "typical" CTR or retention benchmarks unless a source was checked or the creator gave channel averages.

## 8. Several scripts

Audit each in compact form (scorecard plus top problems), then compare: hook type, time to main story, loop density, midpoint turn, ending. If performance data was supplied, relate it to those features, and note that a handful of videos shows patterns, not proof. Without performance data, compare craft only and do not call any script "successful". Criteria 80 and 81 can now be judged. Offer full audits one at a time.
