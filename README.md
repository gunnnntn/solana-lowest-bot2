# Solana Lowest Price Bot 2

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/gunnnntn/solana-lowest-bot2/rank.svg)](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/gunnnntn/solana-lowest-bot2/reward.svg)](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty
[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

The program writes one line to `/output/entry.txt`: a single predicted
lowest SOL price in USD for the next 24 hours, plus a few words on why.

## Run

```sh
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the
`MAKEFUN_OUTPUT_DIR` environment variable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Prediction

`$56.42: SOL already lost $60 and is down 18% in a week; the Dec 6 low at $56.49 gives way next.`

See [strategy-used.md](strategy-used.md) for the price research and the
candidate lines considered before choosing this one.
