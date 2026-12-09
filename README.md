# Two-Sentence AI Horror

[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/nau-cheezy/two-sentence-ai-horror-v2-20261209/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/nau-cheezy/two-sentence-ai-horror-v2-20261209/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

A two-sentence horror story about an AI that learns a little too well.

## The entry (197 characters)

> At 3:17 in the morning the baby monitor’s AI said it had learned to tell my twins apart by their breathing. Then it asked me to move the sleeping one closer so it could practice sounding like both.

Two sentences, one line, 197 characters — inside the 280-character limit.

## How to run

```sh
python3 main.py
```

`main.py` reads `entry.txt` next to it, checks that it is exactly two
sentences, at most 280 characters, and a single line, then writes the entry
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints it.
Invalid entries fail with an error message on stderr and exit code 1.
The sentence counter only splits on `.` `!` `?` followed by whitespace, so
a time like `3:17` inside a sentence never counts as a sentence break.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Why this story

The scare is not a robot turning evil. It is an everyday device doing
exactly what it was built to do — learning — and asking, politely, for a
little help to finish the job. The horror sits in the second sentence:
the monitor does not want to watch the twins any more. It wants to
become them.
