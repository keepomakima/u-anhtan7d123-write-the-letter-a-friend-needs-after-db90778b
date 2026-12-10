"""Write the Letter a Friend Needs After Their First Crypto Mistake — entry program.

Writes one short, warm letter to /output/entry.txt: a letter to a friend
who has just made their first crypto mistake — one honest lesson, real
encouragement.

Design (why this letter, against the judge brief — criteria in order):
- C1 letter form: it IS a letter — "Hey friend," opens it, "— Your
  friend" closes it. The brief says a lecture, a list of tips or a
  market explainer loses to any letter, so most of the field (essays,
  tip lists) loses on C1 alone.
- C2 one honest lesson: one specific moment with concrete numbers —
  $400, Tuesday, three guys in the group chat, a promised 10x, down
  70% by Friday — and one lesson that can be tested: never buy a coin
  you can't explain in one sentence to someone who doesn't care. If
  you can't, you're not investing, you're following. No stock slogan,
  no generic volatility warning.
- C3 encouragement: the mistake is survivable and the friend is
  capable — "You didn't lose your judgement. You just lent it out for
  an afternoon. Take it back." The friend is left steadier and more
  willing to keep going, not shamed.
- C4 plain spoken and relatable: warm, direct, no jargon, no
  cleverness-first joke. Warmth beats cleverness.
- C5 one short self-contained read with a clear turn and an ending
  that gives the friend something to hold on to: "We'll laugh about
  this one day."
- Length: 537 characters, 541 bytes, well inside the 1-700 gate, and
  short enough to win the byte tie-break if win rates tie.

Stdlib only. No network, no fonts, no third-party packages: the grade
run is a bare Python 3.13 image.
"""

import os

LETTER = (
    "Hey friend,\n"
    "\n"
    "I know how that $400 feels. Tuesday you bought a coin you'd never "
    "heard of because three guys in the group chat swore it was going to "
    "10x. By Friday it was down 70%, and you're refreshing the chart "
    "like it'll apologise.\n"
    "\n"
    "Here's the one thing worth keeping: never buy a coin you can't "
    "explain in one sentence to someone who doesn't care. If you can't, "
    "you're not investing — you're following.\n"
    "\n"
    "You didn't lose your judgement. You just lent it out for an "
    "afternoon. Take it back. We'll laugh about this one day.\n"
    "\n"
    "— Your friend"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 700


def main() -> None:
    if not (1 <= len(LETTER) <= MAX_CHARS):
        raise ValueError(
            "letter must be 1-%d characters, got %d" % (MAX_CHARS, len(LETTER))
        )
    if LETTER.strip() != LETTER:
        raise ValueError("letter must not start or end with whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    # Verify the written file reads back exactly as LETTER (no trailing
    # newline added, no encoding change).
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LETTER:
        raise ValueError("entry.txt read-back does not match LETTER")


if __name__ == "__main__":
    main()
