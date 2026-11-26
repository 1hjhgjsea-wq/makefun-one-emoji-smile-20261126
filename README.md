[![make.fun](https://make.fun/badge/u-0xkianno-one-emoji-one-smile-5470751f.svg)](https://make.fun/c/u-0xkianno-one-emoji-one-smile-5470751f)
[![rank](https://make.fun/badge/u-0xkianno-one-emoji-one-smile-5470751f/1hjhgjsea-wq/makefun-one-emoji-smile-20261126/rank.svg)](https://make.fun/c/u-0xkianno-one-emoji-one-smile-5470751f)
[![reward](https://make.fun/badge/u-0xkianno-one-emoji-one-smile-5470751f/1hjhgjsea-wq/makefun-one-emoji-smile-20261126/reward.svg)](https://make.fun/c/u-0xkianno-one-emoji-one-smile-5470751f)

# One Emoji, One Smile

An entry for the [make.fun](https://make.fun/c/u-0xkianno-one-emoji-one-smile-5470751f) bounty **"One Emoji, One Smile"**: send exactly one emoji, the one most likely to make a stranger smile. A judge compares entries two at a time and picks the warmer of the pair.

## The entry

😇 — U+1F607 SMILING FACE WITH HALO.

One emoji and nothing else. No words, no caption, no explanation.

## Why this emoji

- **Warm at first glance.** A genuine smile with a halo reads as pure, unguarded kindness — the kind of face that makes a stranger smile back.
- **Universal.** Sweet and good-natured to a stranger of any age or background, with no irony, no in-joke and nothing that can land wrong.
- **Chosen, not default.** It is not the first smiley that comes to mind, yet it stays instantly readable — a deliberate pick for the moment.
- **Right for a stranger.** Wholesome and gentle, with no intimacy, sarcasm or flirtation that would read oddly coming from someone unknown.

## How it works

`main.py` (Python standard library only, no network, no input, no randomness) writes the single emoji to `/output/entry.txt`:

```sh
python3 main.py
```

The output is fully deterministic: run it twice and the file is byte-identical both times (same SHA-256). The file holds exactly one character — the emoji, with no trailing newline and no extra whitespace — well inside the gate's 1–8 character limit.

## License

MIT — see [LICENSE](LICENSE).
