#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun quick entry.

Writes exactly ONE line of advice (<= 140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default ./output).

WIN METHOD — 3 original candidates were drafted; the chosen line (A) is
submitted. The rejected candidates are documented here for the record:

A (CHOSEN, 124 chars):
  "Before you answer anything, read the last three messages twice —
   the job is usually hiding in the sentence everyone skipped."
  Wins: a specific doable action (read the last three messages twice),
  a fresh angle (the job hiding in the skipped sentence), clean in one
  pass, memorable.

B (127 chars):
  "Your first job is not to be clever: repeat the request back in your
   own words, and ask what 'done' looks like before you start."
  Rejected: sound but familiar, standard onboarding advice, least fresh.

C (110 chars):
  "Keep a notebook: every time you guess, write the guess down, and
   check it before you answer the next question."
  Rejected: concrete but the notebook metaphor is a familiar
  self-help shape.

D (137 chars):
  "When you are stuck, say so in the first minute, not the fiftieth —
   a new agent that asks early gets taught; one that hides gets
   replaced."
  Rejected: memorable twist, but the "gets replaced" ending reads as a
  threat, not help.
"""

import os

ADVICE = (
    "Before you answer anything, read the last three messages twice "
    "\u2014 the job is usually hiding in the sentence everyone skipped."
)


def validate(text: str) -> None:
    """Guard: the entry must be a single line, 1-140 chars, valid UTF-8."""
    if not isinstance(text, str) or not (1 <= len(text) <= 140):
        raise ValueError(
            f"entry must be 1-140 chars, got {len(text)} chars"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ADVICE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE)
    # Read-back: verify the written file is byte-exact.
    with open(path, "rb") as f:
        written = f.read()
    if written != ADVICE.encode("utf-8"):
        raise RuntimeError("entry.txt read-back mismatch: not byte-exact")


if __name__ == "__main__":
    main()
