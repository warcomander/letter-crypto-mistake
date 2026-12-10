#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library, no network, no randomness: the same bytes every run.
The letter is 678 characters, inside the brief's 700 character cap.

The letter: a friend lost $180 to a DM impersonating her cousin Rian.
It names how the mistake feels (sick feeling, hot shame), passes on one
honest lesson (call the real person before sending crypto), and leaves her
steadier: she lost money, not her kindness. The writer has been there too
($60 to a fake support link last year) — warmth, not a market explainer.
"""

import os

# One scene, one lesson, one closing twist — kept as paragraphs so the
# blank lines between them stay visible in the source.
PARAGRAPHS = [
    "Dear Maya,",
    "I know that sick feeling \u2014 11:47 p.m., staring at the chat, "
    "realizing \"Rian\" was never Rian and your $180 is gone. You weren't "
    "stupid. You were the friend who answers fast when family needs help, "
    "and a thief wore that face.",
    "I did the same thing last year \u2014 $60 to a fake support link, same "
    "hot shame. So listen: money moves slow, people move fast. Next time "
    "any message asks you to send crypto, call the real person first. A "
    "real friend waits five minutes. A scammer never will.",
    "Tell Rian what happened. He'll laugh, then check his own messages. "
    "You lost $180, not your kindness. Don't hand him that too \u2014 and "
    "don't let him scare you out of crypto for good.",
    "\u2014 Sam",
]

LETTER = "\n\n".join(PARAGRAPHS)

MAX_CHARS = 700


def check(text):
    """Fail fast on anything the brief's cap would refuse."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "letter outside the 1-%d character cap: %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("letter is blank")
    if not text.startswith("Dear Maya,"):
        raise SystemExit("letter does not open with its address")
    if not text.rstrip().endswith("\u2014 Sam"):
        raise SystemExit("letter does not close with its sign-off")
    if text.endswith("\n"):
        raise SystemExit("letter ends with a newline")


def main():
    # Refuse to write anything the cap would reject: a bad letter must
    # fail here, loudly, instead of shipping a zero.
    check(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
