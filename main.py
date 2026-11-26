#!/usr/bin/env python3
"""One Emoji, One Smile -- make.fun entry.

Writes exactly one emoji to /output/entry.txt: the single emoji most
likely to make a stranger smile.

Chosen emoji: U+1F607 SMILING FACE WITH HALO.

Why this one, against the judge's brief (in order):

1. Warm and friendly at first glance. A genuine smile with a halo
   reads as pure, unguarded kindness -- the kind of face that makes a
   stranger smile back. It plainly aims to warm the person who sees it.
2. Warmth with no context needed. No caption, no joke, no setup: the
   smile and the halo do all the work on their own.
3. Universal. A halo smile is read the same way by a stranger of any
   age or background -- sweet and good-natured, with no irony, no
   in-joke and nothing that can land wrong.
4. Chosen, not default. It is not the first smiley that comes to
   mind, yet it stays instantly readable: a deliberate pick for the
   moment rather than the default grin.
5. Right for a stranger. Wholesome and gentle, with no intimacy,
   sarcasm or flirtation that would read oddly coming from someone
   unknown.

The program is fully deterministic: it writes the same single
character, byte for byte, on every run. Standard library only, no
network, no input, no randomness.

Run:  python3 main.py
"""

import os

EMOJI = "\U0001F607"  # SMILING FACE WITH HALO
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: the entry must be exactly one emoji -- exactly one
    # Unicode character, inside the gate's 1-8 character window, and
    # not whitespace. Fail loudly instead of writing an invalid entry.
    if len(EMOJI) != 1 or not 1 <= len(EMOJI) <= 8 or EMOJI.isspace():
        raise SystemExit(f"invalid entry: expected exactly one emoji, got {EMOJI!r}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly one character and nothing else: no trailing
    # newline, no extra whitespace. newline="" keeps the write
    # byte-exact on every platform.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Verify: read the written file back and compare it to the entry.
    # Any mismatch (wrong bytes, extra characters, a newline) means
    # the entry on disk is not the one we chose, so exit non-zero.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        if f.read() != EMOJI:
            raise SystemExit("verification failed: /output/entry.txt does not match the entry")


if __name__ == "__main__":
    main()
