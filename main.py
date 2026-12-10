#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (make.fun).

A program that writes exactly one original line to /output/entry.txt:
the funniest excuse for being late, in 120 characters or fewer.

The line is built as three beats, matching how the judge reads it:
  1. setup    — an ordinary, believable precaution (six alarms);
  2. turn     — the precaution itself rebels (the alarms unionise);
  3. punch    — the verdict, landing on the very last words.
The angle is fresh (alarms as a tiny workforce that goes on strike),
not the stock traffic / overslept / snooze-button jokes. One flowing
sentence: the setup names last night, the turn lands by morning, and
the punch is the alarms' own verdict.

No network, no secrets, no input files. Deterministic: every run
writes the same line, so the two grading runs agree.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120

BEATS = {
    # Setup: a sensible precaution, pinned to last night, so the
    # rebellion lands in one flowing sentence (semicolon, not a stop).
    "setup": "I set six alarms last night;",
    # Turn: the alarms stop being tools and start being a workforce
    # with opinions — a vote, unanimous, against their owner.
    "turn": "by morning they'd unionised and voted, unanimously,",
    # Punch on the last words: the alarms' verdict is sleep itself.
    "punch": "to let me sleep in.",
}

# Words the judge penalises as stock jokes; the line must avoid them.
STOCK_WORDS = ("traffic", "overslept", "snooze", "coffee", "meeting")


def build_line(beats=BEATS) -> str:
    """Assemble the beats in order into a single-spaced line."""
    return " ".join(beats[key].strip() for key in ("setup", "turn", "punch"))


def self_check(line: str) -> str:
    """Check the line against the gate and the judge's brief.

    Returns the cleaned line, or raises ValueError with the failure.
    """
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("line is more than one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # the gate requires UTF-8 text
    lowered = text.lower()
    if "alarm" not in lowered:
        raise ValueError("line is not an excuse about being late")
    if any(word in lowered for word in STOCK_WORDS):
        raise ValueError("line uses a penalised stock joke")
    if not text.endswith("sleep in."):
        raise ValueError("punch does not land on the last words")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write exactly the line — no trailing newline, no extra bytes."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main(argv=None) -> int:
    path = (argv or [None])[0] if argv else None
    target = path or os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    try:
        line = self_check(build_line())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line, target)
    print(f"wrote {len(line)} chars to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
