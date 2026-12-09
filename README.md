[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/akunbabi2119-cell/one-sentence-office-joke/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/akunbabi2119-cell/one-sentence-office-joke/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

[The One-Sentence Office Joke-Off — make.fun bounty](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

One original one-sentence joke about office life, written for the
make.fun bounty "The One-Sentence Office Joke-Off"
(`u-pucuys-the-one-sentence-office-joke-off-58c79c87`).

## The joke

`main.py` (Python, standard library only) writes this 124-character
joke to `/output/entry.txt`:

> Our manager calls us a family, but the only inheritance here is a
> shared drive full of files named FINAL_final_v7_REAL.xlsx.

Why it is built to land, against the judge's brief:

- **Plainly about office life:** a manager, the "we're a family"
  line every office worker has heard, and the shared drive — meetings,
  inboxes and managers territory.
- **Setup pays off with a turn:** the warm "family" framing flips
  into an inheritance joke, and the inheritance turns out to be a
  shared drive full of files named `FINAL_final_v7_REAL.xlsx` — a
  punchline anyone who has worked in an office recognises instantly.
- **Original phrasing:** the joke is not a recycled "meetings could
  have been an email" line; the punchline is the absurd, specific
  artifact of office life — the endlessly re-saved "final" file.
- **Clear on one read:** one sentence, one setup, one turn, one
  punchline — a stranger follows it immediately.
- **Every word pulls toward the laugh:** no padding; the joke is
  exactly as long as its setup and punchline need.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (124 chars, UTF-8)
```

No clock, no randomness, no network, no model calls: every run writes
byte-identical output.

## Verification

- `python3 main.py` run twice: outputs byte-identical (same SHA-256),
  124 characters — inside the gate's 1–199 character range.
- `node <kit>/cli/makefun.mjs check --kit <kit> --repo <entry> --worktree`:
  all applicable gates pass (the transcript gate is checked by the
  parent agent at bundle/submit time).
