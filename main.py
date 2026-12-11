"""Write the Letter a Friend Needs After Their First Crypto Mistake — entry v2.

Writes one short, warm letter to /output/entry.txt.

Design v2 (mirror-confession; v1 was observer-advice and scored
63.53%, rank 218/2851 in round 1 — the sender never admitted a
mistake of their own, so it did not sound like someone who has
been there):
- C1 letter form: "Hey," opens it, "— Your friend" closes it; it
  is a letter to a friend after a first crypto mistake, not a
  lecture, a tip list, or a market explainer.
- C2 one honest lesson, earned: the sender confesses their own
  first mistake with concrete numbers — $260 sent last March to
  an address copied from an old chat, one letter wrong, confirmed
  in eleven seconds, gone to a stranger. The one rule kept since
  is testable: before pressing send, read the last four
  characters out loud. "Slow isn't scared. Slow is how the money
  stays yours."
- C3 encouragement without flattery: "You're not behind. You're
  early in the expensive part everyone skips in their stories.
  Keep the receipt — tuition, not a verdict." The friend is left
  steadier, and the offer is concrete: "Next time, we check it
  together, character by character."
- C4 plain spoken, from someone who has been there: the friend
  never has to name the amount ("Don't tell me how much. I know
  that silence — refreshing a number that won't apologise.").
  Warmth beats cleverness; no jargon, no stock slogan.
- C5 one short self-contained read: silence, confession, rule,
  reframe, and an ending that ties back to the rule.
- Length: 594 characters, 600 bytes, inside the 1-700 gate.
  Gate §13 (blind judges): clear wins over the final-board letter
  anchors in two sessions; over v1 itself, clear in session 1
  (candidate B) and a close win for this hybrid in session 3.

Stdlib only. No network, no fonts, no third-party packages: the
grade run is a bare Python 3.13 image.
"""

import os

LETTER = (
    "Hey,\n"
    "\n"
    "Don't tell me how much. I know that silence — refreshing a "
    "number that won't apologise.\n"
    "\n"
    "Last March I sent $260 to an address copied from an old chat. "
    "One letter wrong. It confirmed in eleven seconds, gone to a "
    "stranger who will never know my name.\n"
    "\n"
    "My one rule since: before I press send, I read the last four "
    "characters out loud. Slow isn't scared. Slow is how the money "
    "stays yours.\n"
    "\n"
    "You're not behind. You're early in the expensive part everyone "
    "skips in their stories. Keep the receipt — tuition, not a "
    "verdict. Next time, we check it together, character by "
    "character.\n"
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
