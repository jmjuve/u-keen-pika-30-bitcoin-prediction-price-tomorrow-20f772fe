# Bitcoin Prediction Price Tomorrow

[![Make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![Rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/jmjuve/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![Reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/jmjuve/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

A [make.fun](https://make.fun) bounty entry: one short Bitcoin price forecast
for the close of the day after entries close (Sunday 2026-12-06, UTC), plus
a sentence or two of reasoning behind the number.

## The forecast

> $54,800 at Sunday close. Bitcoin flushed 12% on Dec 3 to $50,990 -- a liquidation cascade, not a bleed -- and buyers retook $52,000 in hours. A 38-50% retrace of the $59,500-$51,000 drop is $54,200-$55,200; $54,800 sits mid-band. Lose $51,000 and the call is void, $47,000 opens.

The case: the Dec 3 flush to $50,990 was a liquidation cascade, not a slow
bleed, and spot buyers reclaimed $52,000 within hours — so the Sunday close
should retrace part of the drop rather than extend it. The 38-50%
retracement band of the $59,500 to $51,000 fall is $54,200-$55,200, and
$54,800 sits in the middle of it. The broken $59,000 support caps any
V-shape back up, and the call names its own invalidation: lose $51,000 and
it is void, with $47,000 next.

## Run

```sh
python3 main.py
```

This writes the forecast to `out/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, e.g. `/output/entry.txt` in the grader sandbox).

## License

MIT — see [LICENSE](LICENSE).
