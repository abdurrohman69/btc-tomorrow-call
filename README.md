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

The upgraded call commits to one direction — fade the relief bounce to an
exact **$45,800** close — names one specific catalyst for the next 24 hours
(the Fed dot plot signalling another January hike), and gives one exact
invalidation: a close above **$48,767**, the double-stall level.

Levels are anchored to verified market data at 2026-12-08T18:13Z: BTC
$47,543.38, day range $46,191.05–$48,266.67, 7 Dec high $48,766.96, 5 Dec
low $40,832.87. The 9 Dec 25bp Fed hike is fully priced, so the new
information is the dot plot and 2027 path — that is the catalyst sellers
fade into.

## Run

```sh
python3 main.py            # writes /output/entry.txt, prints the call
```

## Example output

> Tomorrow BTC closes at $45,800: the relief bounce from $40,833 has
> stalled twice under $48,767, and a Fed dot plot signalling another
> January hike gives sellers the catalyst to fade it. Wrong on a close
> above $48,767; that opens $50,000.

2 sentences — inside the 1–400 character gate.

## License

MIT — see `LICENSE`.
