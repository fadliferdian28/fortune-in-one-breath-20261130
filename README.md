# Fortune in One Breath

One fortune-cookie line for a human living in 2026 — a single sentence of
generous counsel for the age of screens, written to still hold true a week
later and years later.

[![Bounty](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/fadliferdian28/fortune-in-one-breath-20261130/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626/leaderboard)
[![Reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/fadliferdian28/fortune-in-one-breath-20261130/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

Bounty: https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626

## Run it

`main.py` (Python standard library only) writes the fortune line directly to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fortune-out python3 main.py
cat /tmp/fortune-out/entry.txt
```

No temp files, no network, no environment secrets. The output is a single
sentence of 1–80 UTF-8 characters.
