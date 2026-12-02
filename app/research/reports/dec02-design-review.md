# Design review of the TikTok crypto-agent prompt

2 Dec 2026. Written by Claude (the lead), not by a research agent. It reads
the prompt in `dec02-the-prompt.md` as an engineering design and asks one
question: if this were built exactly as written, would it be a sound way to
put money at risk? A separate agent was asked to attack this review and
argue the other side; see `dec02-steelman.md`.

Two kinds of statement appear below and are marked:
- **[TEXT]** can be checked by reading the prompt, or the X article it was
  built from ("How to Use Jev to Build a 24/7 HFT Trading System",
  @RohOnChain, 19 Sep 2026, read on 2 Dec 2026 in the copy at
  youmind.com/landing/x-viral-articles/jev-hft-trading-system).
- **[JUDGMENT]** is my own reasoning. Facts about prices, fees, law and
  track records are not argued here; they are in the other `dec02-*`
  reports.

## Short answer

The prompt is tidy about safety habits and silent about the only thing that
decides whether a trading system makes money: evidence that its
predictions are right more often than the costs require. It contains no
test of that at any point. It also glues together two different kinds of
trading that do not fit, sizes bets from a number nobody has checked, and
asks an AI to rewrite a live-money system every night with no one able to
review the change. Built as written it would be a well-organised way to
lose the costs.

## What the prompt gets right

Being fair to it first. [TEXT] These instructions are sound and match
this repo's own rules:

- Hard limits live in ordinary code that the AI cannot override, checked
  before every order.
- Anything that can be calculated (prices, spread, volatility, drawdown) is
  calculated in code, not guessed by a model.
- No number may use information from the future ("strict causal
  timestamps").
- Build the case against every idea and say what would prove it wrong.
- "Prioritize a system that survives over one that looks profitable."

[JUDGMENT] All of that is hygiene. Hygiene stops a system blowing up from
a bug. It does not make the predictions good. FX Desk in this repo had all
of it, was tested honestly, and showed no edge.

## The problems, most serious first

### 1. Nothing in it tests whether the predictions are any good

[TEXT] The prompt goes from research straight to "executes them
automatically". It has no backtest, no trial on paper, no comparison
against a simple rule, and no pass mark fixed in advance.

[TEXT] The article it was built from does have that step, and the prompt
dropped it. The article says: "Do not backtest 'did Jev predict price'.
Test the whole policy. Four baselines on identical data, features, costs,
and limits", and says Jev can "drive fractional Kelly **after you verify
calibration**". It also says, in its own list of limits, that Jev cannot
"turn a losing strategy into a winning one" and "Edge is still your job."

[JUDGMENT] So the one sentence that matters most in the source ("edge is
still your job") is the one the TikTok version leaves out. A reader of the
prompt is left believing the model supplies the edge.

### 2. Two different kinds of trading are glued together

[TEXT] The research section asks for slow ideas: coins whose price is out
of line with "fundamentals, adoption, or upcoming catalysts", judged on
supply, unlocks, revenue, users and so on. Ideas like that play out over
weeks or months.

[TEXT] The live section asks for a decision "on every candle" from "the
live order book", shown to the model as a snapshot "under 400 tokens"
containing mid price, spread, imbalance, volatility, inventory and
drawdown. That is second-by-second trading.

[JUDGMENT] The live model never sees the research. A 400-token snapshot of
an order book cannot hold "fees accrue to this token and an unlock is due
in March". So the research ends up choosing only *which coins* to watch,
and the buy and sell decisions come from short-term order-book readings.
Whatever value the slow research might have is not what gets traded.

[TEXT] The source article is about something else again: market making,
which means resting buy and sell orders and earning the gap between them.
Its questions to the model are "is this a good moment to quote?" The
TikTok prompt swapped those for "direction: long, short, or neutral" and
"buy, sell, or hold". [JUDGMENT] "Which way will the price go next?" is a
harder question than the one the article's design was built around, and
the article itself says of that question: "Every failed AI bot i have
reviewed asked the model to trade. Look at BTC, tell me what to do. That
question is unanswerable at any latency."

### 3. Bet size comes from a number nobody has checked

[TEXT] The prompt sizes each trade "with fractional Kelly from Jev's
calibrated probability, capped at quarter Kelly" and only trades when
"direction confidence is above 0.80". The article gives the formula as
"(2p - 1) capped at quarter".

[JUDGMENT] Kelly sizing turns a probability into a share of the account.
It is only safe if the probability is true. Taken at its word, a
confidence of 0.80 gives 2 x 0.80 - 1 = 0.60, and a quarter of that is
0.15: fifteen percent of the account on one trade. (Read the other way,
as "never more than a quarter", it is 25 percent.) This repo's own rule is
1 percent. The prompt's own stop-everything limit is a 15 percent fall. If
the 0.80 is really closer to a coin flip, a short losing run ends the
experiment. The arithmetic is in `dec02-costs-arithmetic.md`.

[TEXT] The formula 2p - 1 also assumes a win and a loss are the same size.
The prompt never says where a losing trade is closed. It has no stop-loss
rule at all, only account-level limits.

[TEXT] The article admits the calibration is not the user's: "RLCD
calibrates against TypeSafe's distribution, not yours." What the company
itself claims is in `dec02-jev-typesafe.md`.

### 4. It rewrites itself every night with nobody checking

[TEXT] "Every night, review the full session ... rewrite the Jev schema,
and ship the improved version ... before the next open. The loop compounds
while the operator sleeps."

[JUDGMENT] Three separate faults:
- **One night is far too little data.** With the gates the prompt sets,
  a night may produce a handful of trades. Telling skill from luck takes
  hundreds. Changing the rules on a handful is chasing noise, and it will
  feel like progress. Numbers in `dec02-costs-arithmetic.md`.
- **A system that changes daily can never be judged.** No version runs
  long enough to know whether it works. This repo did the opposite with FX
  Desk: fix the rules and the pass marks first, then test, then do not
  touch.
- **Nobody reviews the change.** The prompt says both "the operator only
  approves the gates" and that the system ships changes "while the
  operator sleeps". Those cannot both be true. For an owner who cannot
  read code the approval would be a formality either way.

### 5. The prompt breaks its own safety rule

[TEXT] Its final check asks: "Is any hard limit delegated to the model
instead of the code?" Its own schema then asks the model for "risk_state
... safe, near_limit, or reduce" and fires "only when ... risk_state is
safe". Whether the account is near a limit is arithmetic that the code
already knows exactly. [JUDGMENT] This is a small point in practice,
because the hard limits in code still apply, but it shows the prompt was
assembled from parts rather than thought through.

[TEXT] It also sends the hardest moments back to a slow chat model: "If
Jev confidence drops below 0.60 or the regime flips to crisis, escalate
the decision back up to Opus 5.5 for a deep re-read." [JUDGMENT] That is
the "ask the model what to do about BTC" pattern the article calls
unanswerable, used exactly when the market is moving fastest.

### 6. The speed claim does not matter here

[TEXT] "roughly 81 milliseconds". The figure appears as `"latencyMs": 81`
in a sample line of the README of a public demo bot (jev-trader). The
article cites that demo as proof. [JUDGMENT] For decisions made once per
candle, a tenth of a second and three seconds are the same thing. Where
speed does decide who wins, the article itself says a model like this "has
no business there". Checked in `dec02-live-evidence.md` and
`dec02-costs-arithmetic.md`.

### 7. What a real system needs that the prompt never mentions

[TEXT] None of these appear anywhere in it:
- which exchange and which market, and whether "short" is even available
  to the person running it (see `dec02-uk-law-tax.md`);
- where each losing trade is closed;
- how much money, and whether the running costs make sense at that size;
- where the research numbers come from (funding, open interest, unlocks
  and holder data mostly sit behind accounts or paid feeds, and the prompt
  says "never invent metrics");
- how the exchange keys are stored, and that they must not be able to
  withdraw money;
- what happens after the 15 percent stop triggers;
- alerts, outages, partly filled orders, minimum order sizes;
- the tax record of every trade.

### 8. Signs of how it was put together

[TEXT] "never blur then", "finalists with these", "toxic_flow is a noun"
(the article's word is "Noul"), "before the next open" for a market that
never closes, "every candle" in one place and "every block" in another,
the product name spelled three ways, and a website address that is not
the product's. [JUDGMENT] It reads as an advert retyped by hand from a
video or image, not as something its poster ran.

## What this means for this owner in particular

[JUDGMENT]
- The design puts a person in charge of "approving the gates". Every gate
  is a judgement about a specification, an architecture or code. He has
  said he cannot make those judgements, so in practice the AI would be
  approving its own work with his money.
- It needs things only he can do and pay for: the AgenKit subscription,
  access to Jev, an exchange account with trading keys, a server that is
  always on, and metered Claude usage for the nightly review. Costs in
  `dec02-costs-arithmetic.md`.
- It has the same shape as the two trading systems already in this repo
  (rules taken from online trading content, turned into code). Both were
  tested honestly and neither showed an edge. This one differs mainly in
  leaving the test out.

## If the core claim were ever to be tested honestly

Recorded so that it is not reinvented, not as a recommendation.

The claim that matters is narrow: "when Jev says a move is at least 80
percent likely, it happens about 80 percent of the time, and the move is
bigger than the cost of trading it." That can be tested with no money at
risk and without AgenKit:

1. Decide the pass marks first and commit them (minimum number of events,
   required hit rate in the 0.80 bin, required average move after costs,
   and a comparison against a coin flip and a simple momentum rule).
2. Record public prices and order books for two or three large coins and
   ask Jev the prompt's questions on each candle. Place no orders.
3. Wait until the sample is big enough, then read the result once.

It needs Jev access (his sign-up), a small always-on job and several weeks
of waiting. A pass would justify nothing more than a longer test. My own
expectation, as a judgment and not a measurement, is that it would fail,
for the reason in section 2: short-term direction from public order-book
data is the most competed-for prediction in markets.
