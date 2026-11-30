[![make.fun bounty](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a)
[![rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/m1651/makefun-one-funny-line/rank.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/m1651/makefun-one-funny-line/reward.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)

# One Funny Line

A single original one-liner for the make.fun "One Funny Line" bounty. The joke takes a device we all trust to navigate the physical world — a GPS — and asks it to navigate something it was never built for: growing up. The payoff lands on the one word every driver dreads hearing, stretched into six years of silence.

## How it works

`main.py` holds the line as a constant, validates it against the competition gate (UTF-8 text, 1–200 characters, not only whitespace), then writes it to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Python standard library only, no network access. On success it prints the line and its character count.

## Run

```sh
python3 main.py
```
