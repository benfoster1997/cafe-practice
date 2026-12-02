# How far the price moves per candle, against what a trade costs

2 Dec 2026. Measured by Claude (the lead) from Kraken's public price data
and Kraken's own fee page. No account or key was used. An independent
agent was asked to redo it from scratch; see `dec02-verify-arithmetic.md`.

- Script: `app/research/workflows/dec02_candle_moves.py`
- Full output: `app/research/raw/dec02-candle-moves-output.txt`

## The question

The prompt has the bot decide "buy, sell, or hold" on every candle. A
candle is one slice of time on a price chart (one minute, one hour, one
day). Before asking whether an AI can predict the next candle, ask
something simpler: **is the next candle big enough to pay for the trade?**

## Short answer

No, not at any speed faster than about a day, and at a beginner's fee level
barely then.

- Buying and then selling through Kraken's API costs a new customer about
  **1.6% of the trade** if the orders fill immediately ("taker"), or
  **0.8%** if they wait in the queue ("maker", which may not fill).
- Bitcoin's average move is about **0.03% in a minute, 0.1% in five
  minutes, 0.4% in an hour, 0.55% in four hours and 1.55% in a day**.
- So at the beginner fee level, on candles of four hours or less the
  average bitcoin move is smaller than the fee. **Even a bot that guessed
  the direction of every single candle correctly would lose money on
  average.** On daily candles, at that fee level, it would need to be
  right about three times in four with queued orders, and cannot break
  even at all with immediate orders.

## The fees (Kraken's own page, read 2 Dec 2026)

https://www.kraken.com/pro/fees and the UK version
https://www.kraken.com/gb/pro/fees show the same table for ordinary
("spot") buying and selling. The fee depends on how much you traded in the
last 30 days:

| 30-day trading volume | Maker fee | Taker fee | Round trip, maker | Round trip, taker |
|---|---|---|---|---|
| Tier 1: from $0 | 0.40% | 0.80% | 0.80% | 1.60% |
| Tier 2: from $2,500 | 0.30% | 0.60% | 0.60% | 1.20% |
| Tier 3: from $10,000 | 0.22% | 0.38% | 0.44% | 0.76% |
| Tier 6: from $100,000 | 0.12% | 0.25% | 0.24% | 0.50% |

The gap between the best buy and sell prices at the moment of measuring
was tiny for bitcoin and ether (under 0.01%) and about 0.11% for Solana
in pounds; it is included in the taker figures below. A bot that trades a
lot would climb the tiers, so three tiers are shown.

These fees are higher than the figures in Claude's own memory (0.25% and
0.40%), which is why they were read from the page and not remembered.

## The moves (Kraken public API, 719 candles of each length)

Bitcoin in pounds (XBT/GBP). "Win rate needed" is how often the direction
call must be right to break even, if a right call earns the average move
and a wrong call loses it. "Never" means the fee is bigger than the
average move, so even 100% right loses.

| Candle | Period covered | Average move | Candles that moved more than the Tier 1 taker cost | Win rate needed, Tier 1 (taker / maker) | Tier 3 (taker / maker) | Tier 6 (taker / maker) |
|---|---|---|---|---|---|---|
| 1 minute | last 12 hours | 0.027% | 0.0% | never / never | never / never | never / never |
| 5 minutes | last 60 hours | 0.107% | 0.0% | never / never | never / never | never / never |
| 15 minutes | last 7 days | 0.180% | 0.1% | never / never | never / never | never / never |
| 1 hour | last 30 days | 0.392% | 2.4% | never / never | never / never | never / 81% |
| 4 hours | last 120 days | 0.548% | 6.0% | never / never | never / 90% | 96% / 72% |
| 1 day | last 719 days | 1.550% | 35.0% | never / 76% | 75% / 64% | 66% / 58% |

Ether and Solana in pounds, and bitcoin in dollars, give the same picture.
Their daily moves are larger (ether 2.4%, Solana 2.8% on average), which
brings the daily requirement at Tier 1 down to 83% taker / 67% maker for
ether and 80% / 64% for Solana. At Tier 1, no candle of one hour or less
breaks even on any of them, even with every call right.

## What this does and does not show

It shows that **trading cost alone rules out the fast version** of what
the prompt describes on an ordinary exchange. Speed ("81 milliseconds")
makes this worse, not better: the faster you trade, the smaller each move
and the more often you pay the fee.

It does not show that no slower strategy can work. Limits of this check:

- It assumes each trade lasts exactly one candle. Holding longer means
  bigger moves, which is what the daily row shows.
- It assumes right and wrong calls are the same size. A method that is
  right mainly on the big moves would need a lower win rate.
- The short candles cover only recent days (the public API gives 720
  candles of each length), and bitcoin fell about a fifth over the last
  month, so these moves may be larger than usual. That flatters the
  trader, not the reverse.
- Other venues charge less. The costs report covers them, and the law
  report covers which of them a UK resident can use.
- Whether any method actually calls direction right 64% to 76% of the
  time is a question for the evidence report (`dec02-live-evidence.md`),
  not for this one.
