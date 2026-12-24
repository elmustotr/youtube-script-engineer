![A YouTube script page with red-pen corrections, next to the title YouTube Script Engineer](assets/cover.png)

# YouTube Script Engineer

A Claude Skill that audits YouTube scripts against 100 fixed criteria, checks facts, rewrites the weak parts and plans the visuals scene by scene. Built for faceless, documentary, history, science, psychology, finance, educational, storytelling and AI-generated channels, long-form and Shorts, in any language.

## How it works

1. Claude reads what you supply: script, title, thumbnail, analytics or several scripts.
2. It judges all 100 criteria, each with a quote from your script, a reason, a fix and a priority.
3. A script counts the score and checks that no criterion is missing and that every quote is real.
4. Claude checks facts, rewrites the script, and compares the numbers and names in the new version with the original.
5. You get a report in 14 sections (A to N), including a clean final script for voiceover.

Missing material is marked "not supplied" and left out of the score. The score measures script quality. It does not predict views.

| Mode | You get |
|---|---|
| Full audit (default) | All 100 criteria, score, rewrite, fact-check, visual plan |
| Quick audit | The three to five biggest problems and a new opening, no score |

## Install

**Claude app:** download [`youtube-script-engineer.skill`](youtube-script-engineer.skill) and upload it where you manage your skills.

**Claude Code:** copy it into your personal skills folder.

```bash
mkdir -p ~/.claude/skills && cp -r skills/youtube-script-engineer ~/.claude/skills/
```

The helper scripts need Python 3 and nothing else. Without code execution the skill still works, and Claude counts the score by hand.

## Example uses

**1. Script and title, full audit**

> Here is my script for a history channel. The title is "Why Rome's Concrete Still Stands". Audit it and give me the final version for voiceover.

**2. Quick check of a Short**

> Quick audit of this 40-second Short about the placebo effect. Is the hook strong enough?

**3. Published video with a retention graph**

> This video loses half its viewers by 0:40. Here are the script and the retention screenshot. Where do they leave, and what should I change?

You can also paste two or more scripts and ask what the better ones do differently.

## Test case

`examples/` holds a short script with planted mistakes, the full audit of it, and the final script. To check the audit yourself:

```bash
python3 skills/youtube-script-engineer/scripts/score_audit.py examples/sample-audit.md --script examples/sample-script.txt
```

## Folder structure

```
youtube-script-engineer/
├── README.md
├── youtube-script-engineer.skill   (ready to install, built from skills/)
├── assets/                         (cover and social preview images)
├── examples/
│   ├── sample-script.txt
│   ├── sample-audit.md
│   └── sample-final-script.txt
└── skills/
    └── youtube-script-engineer/
        ├── SKILL.md
        ├── references/
        │   ├── checklist.md
        │   ├── methodology.md
        │   ├── fact-check-and-policy.md
        │   ├── rewriting-and-voiceover.md
        │   ├── visual-direction.md
        │   └── output-templates.md
        └── scripts/
            ├── timing.py
            ├── score_audit.py
            └── compare_rewrite.py
```
