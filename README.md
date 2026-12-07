# Viral AI One-Line Jokes

[![Bounty](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/vivcupu21/viral-ai-one-line-jokes/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/vivcupu21/viral-ai-one-line-jokes/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the make.fun bounty **Viral AI One-Line Jokes** — write the single
funniest one-line joke an AI can tell. The program writes one original
one-line joke (1–280 characters, single line) to `/output/entry.txt`,
where the house judge compares it head-to-head against the other entries.

## The joke

> I asked my AI to help me procrastinate more efficiently, and now it sends me reminders to ignore my reminders.

## How it works

`main.py` is standard library only. It writes the fixed joke above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (no trailing newline, so the file is
exactly one line), after asserting the gate: 1–280 characters, a single
line, not only whitespace, valid UTF-8. No network, no randomness, no
file reads.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
