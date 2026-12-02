"""Lead's own check, 2 Dec 2026: how far does the price move per candle,
compared with what one round trip (buy then sell) costs in fees?

Reads JSON files already downloaded from Kraken's PUBLIC API (no account,
no key):
  /0/public/OHLC?pair=<PAIR>&interval=<MINUTES>   (up to 720 candles)
  /0/public/Depth?pair=<PAIR>&count=5             (top of the order book)

Fees are typed in below from Kraken's own page, https://www.kraken.com/pro/fees
(read 2 Dec 2026; the UK page /gb/pro/fees shows the same table). The public
API used to return the fee table and no longer does.

Usage: python3 -I dec02_candle_moves.py <folder-with-json-files>
"""
import json
import statistics
import sys
from pathlib import Path

folder = Path(sys.argv[1])
PAIRS = ["XBTGBP", "ETHGBP", "SOLGBP", "XBTUSD"]
INTERVALS = [1, 5, 15, 60, 240, 1440]
LABEL = {1: "1 min", 5: "5 min", 15: "15 min", 60: "1 hour", 240: "4 hours", 1440: "1 day"}

# Kraken Pro spot fees, percent of the trade: (maker, taker), by 30-day volume.
FEES = {
    "Tier 1 ($0+)": (0.40, 0.80),
    "Tier 3 ($10K+)": (0.22, 0.38),
    "Tier 6 ($100K+)": (0.12, 0.25),
}


def result(path):
    data = json.loads(path.read_text())
    if data.get("error"):
        raise SystemExit(f"{path.name}: {data['error']}")
    return data["result"]


def first_series(res):
    return next(v for k, v in res.items() if k != "last")


def need(cost, avg):
    """Win rate needed to break even when a right call earns the average move
    and a wrong call loses it: (2p - 1) x avg = cost."""
    p = 0.5 + cost / (2 * avg)
    return f"{p * 100:4.0f}%" if p <= 1 else "never"


print("SPREAD at download time (best ask minus best bid, percent of price)")
spread = {}
for pair in PAIRS:
    book = first_series(result(folder / f"depth_{pair}.json"))
    bid, ask = float(book["bids"][0][0]), float(book["asks"][0][0])
    spread[pair] = (ask - bid) / ((ask + bid) / 2) * 100
    print(f"  {pair}: bid {bid:g}  ask {ask:g}  spread {spread[pair]:.4f}%")

print()
print("ROUND-TRIP COST (percent of the position)")
print("  taker = two taker fees + the spread once; maker = two maker fees (may not fill)")
for tier, (maker, taker) in FEES.items():
    line = ", ".join(f"{p} taker {2*taker+spread[p]:.2f}%" for p in PAIRS)
    print(f"  {tier}: maker {2*maker:.2f}% | {line}")

print()
print("MOVES: absolute close-to-close change per candle, percent")
for pair in PAIRS:
    print(f"\n{pair}")
    head = "  candle   | candles | span       | average | median | 90th pct |"
    for tier in FEES:
        head += f" {tier}: >taker cost, p* taker, p* maker |"
    print(head)
    for iv in INTERVALS:
        rows = first_series(result(folder / f"ohlc_{pair}_{iv}.json"))[:-1]  # last candle still forming
        closes = [float(r[4]) for r in rows]
        moves = [abs(b / a - 1) * 100 for a, b in zip(closes, closes[1:])]
        n = len(moves)
        avg = statistics.fmean(moves)
        med = statistics.median(moves)
        p90 = sorted(moves)[int(0.9 * n)]
        span_h = (rows[-1][0] - rows[0][0]) / 3600
        span = f"{span_h:.0f} hours" if span_h < 72 else f"{span_h / 24:.0f} days"
        line = f"  {LABEL[iv]:8s} | {n:7d} | {span:10s} | {avg:6.3f}% | {med:5.3f}% | {p90:7.3f}% |"
        for tier, (maker, taker) in FEES.items():
            rt_t = 2 * taker + spread[pair]
            rt_m = 2 * maker
            share = sum(m > rt_t for m in moves) / n * 100
            line += f" {share:5.1f}%, {need(rt_t, avg)}, {need(rt_m, avg)} |"
        print(line)
