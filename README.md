# Phone Dies at 1%: One-Line Joke Contest

[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/renprayoga/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/renprayoga/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Entry for the [make.fun bounty](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29):
a program that prints one line of at most 140 characters — a joke
about the moment a phone dies at 1% battery.

## The line

> My phone died at 1% while I Googled 'how to save battery' — it found the answer first.

86 characters, one line. It works in three beats: the lived-in panic
(Googling "how to save battery" on a red bar), the death mid-search,
and the punchline on the final word — dying is the ultimate battery
saving, so the phone found the answer first. The joke is on the
searcher, which is all of us.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 86 characters) and also
prints it to stdout. It asserts the line is one line of 1–140
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
