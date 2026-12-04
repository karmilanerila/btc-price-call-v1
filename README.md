# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/karmilanerila/btc-price-call-v1/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/karmilanerila/btc-price-call-v1/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

One forecast for BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026,
written by `main.py` to `/output/entry.txt`.

## The call

> BTC $55,500 at 21:00 WIB 5 Dec. The flush from $59,360 to $50,730 liquidated $2.64B of leverage, then buyers snapped it back 7% to $54,382; reclaiming the broken Nov 21 floor at $55,501 completes the round trip. Wrong if $50,730 breaks again.

Built 4 Dec 2026 from live prices (BTC $52,524 at 03:07 UTC): the 3 Dec
flush from a $59,360 open to the $50,730 low on the NSA quantum warning,
$2.64B of liquidations, and a 7% snap-back to $54,382. The number is the
broken Nov 21 floor itself — a reclaim completes the round trip.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), 242
characters, stdlib only.

[make.fun bounty](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?ref=h379tqrk)
