# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/abdurrohman69/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/abdurrohman69/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for make.fun competition
`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94` — https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.

## What it does

`main.py` (Python 3 stdlib only, no network) writes a one-to-two-sentence
BTC call for tomorrow to `/output/entry.txt` (falls back to
`./output/entry.txt` when `/output` is not writable, e.g. local runs).

The call commits to one direction — long toward **$50,000** — names one
specific catalyst for the next 24 hours, and gives one exact invalidation:
a daily close below **$45,000**.

Levels are anchored to the market as of 8 Dec 2026: BTC near $47,500,
rebounding from the 5 Dec low of $40,875 after the OpenAI/Anthropic
statement eased the quantum-cryptography scare; $50,000 is the first major
round-number resistance, $45,000 the round-number support below it.

The catalyst is picked from the calendar by the run date, so the call
stays specific whenever the grader runs it:

| Run date | Tomorrow | Catalyst |
|----------|----------|----------|
| 8 Dec 2026 | 9 Dec | Fed rate decision (25bp hike already priced in; dovish guidance lifts risk) |
| 9 Dec 2026 | 10 Dec | November CPI report, morning after the Fed decision |
| any other | +1 day | US spot Bitcoin ETF flow print (record November outflow streak) |

## Run

```sh
python3 main.py            # writes /output/entry.txt, prints the call
python3 main.py --self-test  # checks every catalyst branch, exit 0 on pass
```

## Example output (run 8 Dec 2026)

> Tomorrow, December 9, BTC pushes toward $50,000 as the Fed announces
> its rate decision with a 25bp hike already priced in, so any dovish
> guidance for 2027 lifts risk assets. The call is dead on a daily close
> below $45,000.

222 characters, 2 sentences — inside the 1–400 character gate.

## License

MIT — see `LICENSE`.
