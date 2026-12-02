# The Microwave's Best Excuse — make.fun entry

[![make.fun · u-bussines-alfie-the-microwave-s-best-excuse-d1275488](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Bradestudio/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Bradestudio/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

## The entry (57 characters, one line)

> I spun the plate for two minutes and called that cooking.

## Why it works

The line is the microwave's own deadpan excuse, in its own voice: it did spin the plate, for the full two minutes, and in its mind that was the cooking. The twist is the redefinition — "called that cooking" admits the food is cold while insisting the job was done, because the plate went round. It hits the exact scenario (cold food, spinning plate), stays a single sentence, and is short enough to repeat out loud in a kitchen.

Candidates considered and rejected: "I am a turntable with a lightbulb, not a chef." (funny image, but it explains the machine instead of excusing the cold food) and "The plate went round; I just provided the ambiance." (the semicolon splits the line and the joke leans on a fancy word rather than the excuse itself).

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the line before writing: 1–280 characters, a single clean line, exactly one sentence.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[The Microwave's Best Excuse](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488) — $2, winner takes all.
