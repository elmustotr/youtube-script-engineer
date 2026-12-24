# Rewriting and voiceover

## Before rewriting

Write down in one line each: the main idea, the creator's voice (three traits, each with a quoted example) and the facts the script contains. The rewrite may use only those facts, plus ones you checked in this session with a source.

## Rules

- **Fix what the audit found.** Leave good lines alone. If a line passes, the creator's wording stays.
- **Do not add facts.** No new number, quotation, name, source or event. If a stronger line needs a fact you lack, write the best version without it and list the missing fact in section J.
- **Handle weak claims.** Contradicted by a source: correct it and cite the source in J. Not checked: attribute or soften it ("one account says"), or cut it. Never sharpen it.
- **Length follows content.** Cutting is normal. Stay within about 25% above the original runtime unless the creator asked for more; if a fix needs extra time, cut elsewhere or offer the longer version as an option. Do not pad to protect the runtime. If the script falls below a length the creator asked for, say what real material could fill it.
- **Write for the ear.** One idea per sentence, one key number per sentence, natural contractions, and varied sentence length.
- **Write in the script's language,** even when the report is in another one.

## Hooks

Offer three opening options built from different facts in the script, then use the best one in the final script. Useful shapes:

| Shape | How it works |
|---|---|
| Effect first | Show the strange result, hold back the cause |
| Contradiction | Two true facts that should not fit together |
| Concrete moment | One person, one place, one minute before everything changes |
| Wrong belief | State what most people think, then the fact that breaks it |

Each option must be true, fit the title and work with one opening image.

## AI-sounding patterns to remove

"In a world where", "little did they know", "delve", "a testament to", "it's not just X, it's Y", "but here's the thing" used repeatedly, rhetorical questions in a row, reflexive groups of three, adjectives doing a fact's job ("shocking", "incredible"), and closing lines that sum up a moral. In other languages, look for the same habits instead of translations of these phrases.

## Voiceover section (I)

Cover sentence rhythm, words that are hard to say, pauses, and delivery. Give the marked-up version of the hardest passages, not general advice. Marks:

| Mark | Meaning |
|---|---|
| `/` | Short breath |
| `//` | Pause of about one second |
| `**word**` | Stress |
| `[slower]`, `[lower]` | Delivery change until the next line |

Add a pronunciation note for names and foreign words. If you are not sure of one, say so and suggest a recording by a native speaker. For AI voices, write numbers and abbreviations as they should be spoken, and list them.

## After rewriting

Run `scripts/compare_rewrite.py original final`. It lists numbers and names that are only in the rewrite. Each one must be explained by a checked source or removed. Without code execution, make the same comparison by eye.
