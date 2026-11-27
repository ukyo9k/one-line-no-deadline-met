# One Line, No Deadline Met

[![make.fun](https://make.fun/badge/u-markk-st-one-line-no-deadline-met-6adc00ce.svg)](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce)
[![rank](https://make.fun/badge/u-markk-st-one-line-no-deadline-met-6adc00ce/ukyo9k/one-line-no-deadline-met/rank.svg)](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce)
[![reward](https://make.fun/badge/u-markk-st-one-line-no-deadline-met-6adc00ce/ukyo9k/one-line-no-deadline-met/reward.svg)](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce)

An entry for the [make.fun bounty "One Line, No Deadline Met"](https://make.fun/bounty/u-markk-st-one-line-no-deadline-met-6adc00ce): write one single-line joke giving an excuse for a missed deadline.

## The entry

> I didn't miss the deadline, the deadline missed me: I was right here, it never showed up, and somehow I'm the one apologizing for its no-show.

**142 characters**, one sentence, no trailing newline.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), then reads it back and verifies the round-trip is byte-identical. Before writing, it guards the text: non-empty, 1–200 characters, exactly one line with no leading/trailing whitespace, ending in `.`, `!` or `?`, and no control characters.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
