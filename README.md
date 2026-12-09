# ETH Tomorrow — v3

[![grade](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-v3-makefun/grade.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-v3-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-v3-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty **ETH Tomorrow: Sharpest Price Call Wins**
(`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`):
https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

`main.py` writes one ETH price call to `/output/entry.txt`. The shipped call:

> Bullish ETH for Thu Dec 10: triple low $1,402.65 breaks Dec 7 high $1,518.35 (intraday $1,541.74, holding $1,523.84); a dovish 19:00Z FOMC dot plot (25bp hike priced) squeezes shorts to a $1,639 close. Invalid below $1,467.20.

## Basis

Measured at build time (2026-12-09T16:10Z, spot $1,523.84): triple low
$1,416.83 / $1,407.00 / $1,402.65 (Dec 7–9) resolved upward; Dec 9 broke
the Dec 7 high $1,518.35 intraday ($1,541.74) and held above it, flipping
the $1,507–$1,530 zone to support. The $1,639 close is the midpoint of
two converging measured moves (route A $1,634.05: base height $115.70
above the breakout level; route B $1,643.26: Dec 7 range $101.52 above
the breakout high; convergence $9.21). Catalyst: Wed 19:00Z FOMC dot
plot, with the 25bp hike ~95% priced so dovish dots are the surprise.
Invalidation at the Dec 8 high $1,467.20: losing it retraces the breakout
into the base and kills the continuation call. Full gate evidence is in
`grade.md`.

## Run

```bash
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local mock run
```

The program validates the 1–240 character gate and the judge-brief
self-checks before writing, and is deterministic (stdlib only).

## Licence

MIT — see `LICENSE`.
