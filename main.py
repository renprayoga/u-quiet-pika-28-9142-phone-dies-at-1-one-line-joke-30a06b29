#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry program.

Strategy report (Protokol Top 5 — rubric analysis first)
--------------------------------------------------------
Rubric (judge weighs, most important first):
  1. A real joke on one line about a phone dying at 1% battery.
  2. The moment instantly recognisable: the last percent, the
     pleading look at the charger, the hurried goodbye text, the panic.
  3. The turn is unexpected — the laugh comes from a direction the
     reader did not see coming.
  4. Warm and self-recognising, not mocking a person.
  5. Tight wording, no padding before the punchline — lands in one
     breath. Gate: 1-140 characters, exactly one line.

Leaderboard study: the board runs blind rounds (scores hidden, 2,423
submissions already), so no live top-10 scores could be read; the
bounty and leaderboard pages were checked via the public API. Patterns
taken from our own past winning-shaped one-liners instead:
  - three beats with the punchline on the final word (session-expired
    entry: ironic reassurance -> casualty -> punchline);
  - role/frame reversal in the last words (laugh-off entry: the famous
    IT line turned back on the human);
  - a setup that opens as one story and reveals its own doom
    (one-line-laugh entry: the watch charging while pizza is ordered).

Angle chosen: the phone looks for its own rescue. Everyone has
Googled "how to save battery" while the bar is red — and the phone
dies mid-search. The twist: it found the answer first. Dying IS the
ultimate battery saving, so the phone solved the problem by becoming
the problem's victim. It avoids the crowded goodbye-text angle the
brief itself names (the field will be full of truncated "I love y"
lines) and keeps the panic lived-in without mocking anyone — the joke
is on the searcher, i.e. on all of us.

Chosen line (final, 86 characters, one line):
    My phone died at 1% while I Googled 'how to save battery' — it found the answer first.

Program: writes the line to /output/entry.txt (no trailing newline,
so the gate counts exactly the line's characters) and prints it to
stdout. It asserts the line is one line of 1-140 characters before
writing. Deterministic: the line is a constant, no input, no network,
no randomness, Python standard library only.
"""

import os

LINE = (
    "My phone died at 1% while I Googled "
    "'how to save battery' \u2014 it found the answer first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
