# Live evidence: do Jev-driven or AI-driven crypto trading bots make money? (2 Dec 2026)

One of six evidence reports on the TikTok prompt in `dec02-the-prompt.md`.
Slug: live-evidence. Read-only research. Nothing was installed, run, signed
up for or paid for. Third-party code was read as text only.

Labels used on every factual claim: [PRIMARY] read today on the source's own
page; [SECONDARY] a third party reports it; [SEARCH-EXTRACT] seen only in a
search-result snippet; [VENDOR-CLAIM] the seller's own unverified claim about
itself; [CALCULATED] my arithmetic, shown; [NOT CONFIRMED].

Plain-English terms: a "dry run" is pretend trading (real prices, pretend
orders, no money). A "testnet" is a practice network that uses play money. A
"backtest" replays old prices. "Gas" is the fee a blockchain charges for each
order. "bps" means hundredths of one percent.

## The question

Is there verifiable evidence that (a) a trading bot driven by the Jev model,
or (b) AI-model-driven autonomous crypto trading agents in general, make
money after costs, with real money, over a meaningful period? And what are
the base rates for ordinary individuals who trade this way?

## Short answer

1. No. I found no record that an outsider can check of a Jev-driven bot, or any AI-model-driven crypto bot, making money after costs with real money for three months or more.
2. The repo the promoters call "the existence proof" is a demo. Its own files say dry run, stand-in model and "not trying to be profitable"; its author's own video shows pretend fills and a 5% loss in under ten minutes; its server is offline today.
3. Every Jev trading result I found that states a number is a loss or "no skill". The one real-money account lost 1.78% in 17 days (search extract only).
4. With real money, AI models have had winners, but only over days or weeks: in Alpha Arena (17 days) two of six models gained and four lost 31% to 63%; in an academic test (4 weeks) one of four methods gained and none beat simply holding bitcoin.
5. For ordinary people the base rate is poor: regulators and peer-reviewed studies put the share of retail short-term traders who lose at roughly 70% to 97%, and the profits from algorithmic trading go mostly to institutions.

## Findings

### A. jev-trader, the repo called "the existence proof"

1. [PRIMARY] What it is. The README (commit d6254bf, 13 Oct 2026) describes a program that asks a model "buy or sell" for the MON-USDC pair on the Kuru exchange on the Monad blockchain once every block (about every 0.3 seconds) and posts one small limit order each time, replacing the previous one. Source: `/home/user/jarrodwatts/jev-trader/README.md`, cloned from https://github.com/jarrodwatts/jev-trader.

2. [PRIMARY] The public deployment is a dry run on a stand-in model, by the README's own words: "Deployed (dry run, mock model): https://jev-trader-production.up.railway.app". The README also says: "With no `PRIVATE_KEY` it dry-runs: real book, real decisions, simulated fills" and that the default "mock" model "is a momentum heuristic stand-in". Source: README.md, 13 Oct 2026.

3. [PRIMARY] The author's own demo video shows pretend trading and a loss. The 10-second video attached to Jarrod Watts's launch post (16 Sep 2026, 22:48 UTC) shows a "dry run" badge beside a "jev-latest" badge, every row of the trade feed marked "sim", and at its last second: "1,856 calls", "uptime 00:09:32", "long 800 MON", "p&l -115.298 MON (-5.28%)". One second in, it reads "p&l -113.235 MON (-5.19%)". Source: video file served by X at https://video.twimg.com/amplify_video/2100355999064379392/vid/avc1/1812x1080/GZCpxi1k16gkuJyS.mp4, post https://x.com/jarrodwatts/status/2100356151468585346. I saved one still per second and read them.

4. [CALCULATED] That pretend loss is about $2.53 (115.298 MON x $0.021986 per MON, the price on screen) in 9 minutes 32 seconds, after about 1,856 pretend trades of 200 MON each. In the video the bot buys at 0.022007 and sells at 0.021990 on alternate blocks, so each buy-then-sell pair gives up 200 x 0.000017 = $0.0034.

5. [PRIMARY] The text of that same post says the bot "executes real trades". The video attached to it shows "dry run" and "sim". The author's X profile carries a "Monad" business label (Monad is the blockchain the demo runs on). The post had 5,160 likes when read. Source: https://cdn.syndication.twimg.com/tweet-result?id=2100356151468585346&token=a (X's own embed service), read 2 Dec 2026.

6. [PRIMARY] The repo's own design document says who the demo is for and what it is not. SPEC.md: "Who it is for: 1. Crypto Twitter, via a 20-second screen-recorded clip and a link." It specifies a footer: "experimental demo, tiny bankroll, not financial advice, the model is not trying to be profitable." Its success test is that a viewer of a 20-second clip understands it "Then they share it." The repo's CLAUDE.md says: "The demo exists to support this tweet." Source: SPEC.md and CLAUDE.md in the clone, 13 Oct 2026. I did not find the disclaimer wording in the dashboard code of that commit.

7. [PRIMARY] No profit claim and no wallet. The README, SPEC and source contain no profit figure, no win rate and no trading wallet address (the only addresses are the exchange's market and margin contracts). The README's one worked example of a data row shows a loss: `"pnlUsd": -0.003` after 3 blocks. Source: README.md and a search of the clone.

8. [PRIMARY] Pretend losses leave out gas. In the code, a dry-run order is recorded with `gasMon: 0`, so the loss a dry run displays does not include the blockchain fee a real run pays on every order. Source: `src/market.ts` line 137 and `src/trader.ts` in the clone.

9. [PRIMARY] Where "81 milliseconds" comes from. The number 81 appears once in the repo: `"latencyMs": 81` inside the single example data row in the README. That row is timestamped 16 Sep 2026 21:20 UTC [CALCULATED from `"ts": 1789593630676`]. It is one example reading, not an average. The stand-in model is written to wait 80 milliseconds before answering (`await Bun.sleep(80)`), which would give a reading of about 81; I cannot tell which model produced the example row [NOT CONFIRMED]. In the author's video with the real Jev model, single calls read 71 to 162 ms and the running average reads 99 to 100 ms [PRIMARY, same video as finding 3].

10. [SECONDARY] The promotional X article (by @RohOnChain, 19 Sep 2026) turns that example into "Decisions landing in 81 milliseconds", calls the bot "a live market making bot" that "posts a real post-only limit order", and says "That repo is the existence proof." It states no profit or loss figure for any bot. It also says Jev cannot "turn a losing strategy into a winning one" and "Edge is still your job." Source: copy at https://youmind.com/landing/x-viral-articles/jev-hft-trading-system (saved file `youmind-en.html`). The article's opening lines advertise AgenKit.

11. [PRIMARY] Today the server behind the demo is gone. https://jev-trader-production.up.railway.app/ returns HTTP 404 with `"message":"Application not found"` (read 2 Dec 2026, 16:28 UTC). The dashboard page at https://jev-trader.vercel.app/ still loads but its saved copy reads "connecting", "dry run", "waiting for blocks" and was last refreshed about 18 days ago [CALCULATED: Vercel header `age: 1548244` seconds / 86,400].

12. [SECONDARY] Two outside observers saw the same thing in September. A critic's notes dated 17 Sep 2026 record the public server answering `model: jev-latest`, `dryRun: true`, `wallet: null`, with a "Fill on every decided block, `simulated: true`", and describe its pretend fills as "Optimistic; they fill ~100% of decisions". Source: https://raw.githubusercontent.com/russellromney/jevons/main/CONTRAST.md. A Chinese-language X post archived by a third party says the demo "ran 14 hours and lost more than 300%" (my translation). Source: https://hermes-ai.net/jev/case/2100356151468585346/.

13. [NOT CONFIRMED] Whether jev-trader was ever run with real money by its author. The code can do it if given a wallet key. I found no wallet address, transaction or result for a real-money run.

14. What the repo proves and does not prove. It proves that software can put a buy-or-sell question to Jev about a live order book every 0.3 seconds and get an answer in about a tenth of a second, and that code to place an order each block has been written [PRIMARY, findings 1, 3, 9]. It does not prove that the answers beat a coin toss, that the orders would be filled, or that the strategy makes money: its own files say dry run, stand-in model and "not trying to be profitable", and its own video and example row show losses [PRIMARY, findings 2, 3, 6, 7].

### B. The "jevons critique" and the gas figure

15. [PRIMARY] I found the critique: a project named "jevons" by Russell Romney, created 17 Sep 2026, one day after jev-trader. GitHub lists it as a separate project, not a fork. Its README says jev-trader "paper-fills 100% of decisions" and "The demo is a tweet metronome." Its comparison file lists "Cancel+replace every block" under things to remove, with the reason "Destroys queue, gas is the strategy". Sources: https://raw.githubusercontent.com/russellromney/jevons/main/README.md and CONTRAST.md, read 2 Dec 2026.

16. [PRIMARY] The critique is itself only a dry run and claims no profit. Its README opens "A dry-run MON directional-trading research system" and lists "No live size" as a rule. Its launch checklist says "Do not: Claim live on-chain fills; Claim alpha / profitable". Source: same repo, LAUNCH.md.

17. [NOT CONFIRMED] The exact words "428 MON per hour" and "3.5 bps". I did not find either number in the nine documents of the critique repo that I read.

18. [CALCULATED] Both numbers can be rebuilt from jev-trader's own README example, which shows gas of 0.0357 MON per order and a spread of 7.07 bps. Monad produces 3,600 / 0.3 = 12,000 blocks an hour. 12,000 x 0.0357 = 428.4 MON an hour, which is about $9.70 an hour or $233 a day at the example price of $0.022636. Half of 7.07 bps is 3.5 bps.

19. [CALCULATED] What that means. The most a 200 MON order can earn by sitting inside that spread is about 200 x $0.000008 = $0.0016 per fill. Gas on each order is 0.0357 x $0.022636 = $0.0008, paid whether the order fills or not. So about one order in every two would have to be filled just to pay the gas, before any loss from being filled at a bad moment. The repo's own model instructions say "Most blocks do not fill" [PRIMARY: `src/model.ts`]. The repo's default pretend bankroll is $100 [PRIMARY: `.env.example`].

### C. Other public Jev trading results

20. [SEARCH-EXTRACT] "17 Days with Jev: I Put a Sub-Second System One AI on a Real Trading Account" (Towards AI; host blocked, so snippet only). The author ran Jev on a small real account trading KuCoin perpetual futures for 17 days beside an ordinary chat-style AI. Reported result: Jev made 15 real trades and lost 1.78% of the account (minus 4.5 "R"); the other AI made 49 trades and lost 0.75%. The author's conclusion as extracted: neither trader proved an edge. Jev also held one losing trade for 23 hours, answering "hold" each time, until a stop closed it. Source: https://pub.towardsai.net/17-days-with-jev-i-put-a-sub-second-system-one-ai-on-a-real-trading-account-c851c8eba1a1. Date and account size not confirmed.

21. [PRIMARY] OneBullEx's article "Can Jev Trade Crypto? Live Bot Evidence and Risk Checks" (published 21 Sep 2026, updated 22 Sep 2026). OneBullEx is a crypto exchange and the article ends by advertising its own sign-up bonus. Even so its verdict is: Jev in a bot "does not prove the strategy has an edge", and to "Does the Jev trading-bot demo prove it is profitable?" it answers "No." It presents no profitable record. Source: https://www.onebullex.com/explore/can-jev-trade-crypto-live-bot-risk-checks.

22. [SECONDARY] The same article relays a Reddit post: a pretend $100,000 account traded futures every 30 seconds on Jev's calls; after just over 24 hours and 731 trades the author reported a $3,150 loss (3.15%), about $1,650 of it fees, with 21% of trades profitable after fees. Source: OneBullEx article above, citing reddit.com (blocked).

23. [PRIMARY] A post by @MoonGotchi (19 Sep 2026, 24,148 likes) reads: "Jev is INSANE. I built this in an evening and morning. A real-time trading bot ... Fully autonomous. So far it has lost me $31,680." No account evidence is attached, so the loss itself is [NOT CONFIRMED]. Source: https://cdn.syndication.twimg.com/tweet-result?id=2101320141065609294&token=a.

24. [PRIMARY] A post by @abolbuild (17 Sep 2026) reads "I gave Jev $10,000 and let it trade" with a video. A catalogue that lists it notes: "What it does not show is a result, and nothing here should be read as one." Sources: https://cdn.syndication.twimg.com/tweet-result?id=2100523868913807410&token=a and https://echai.ventures/jev?category=Trading.

25. [PRIMARY] jev-trade.com, the Hyperliquid copy of jev-trader by "aowang". Its README says "Five coins, five wallets, real fills". Its own description file says the public desk "is a live testnet demo", meaning play money. Its public status feed today reports `"model":"mock"`, `"dryRun":true`, `"executionEnabled":false`, `"networkLabel":"hyperliquid-testnet"`, all positions flat, and a history that ends on 17 Sep 2026 [CALCULATED from `historicalThroughTs`]. No profit figure is published. Sources: https://raw.githubusercontent.com/aowang-ai/jev-trade/main/README.md, https://www.jev-trade.com/llms.txt, https://bot.jev-trade.com/ (read 2 Dec 2026, 16:46 UTC).

26. [PRIMARY] jev-perp-bot by "dijiclick" (README dated 20 Sep 2026): "nothing beats fees yet". Using Jev as a long, short or flat caller on 8 coins, with fees and slippage included and scored on data not used for tuning: "-17 bps per trade on average, 52% of runs positive. No skill." "It all runs on testnet money." The code is public, so the test can be rerun by others. Source: https://raw.githubusercontent.com/dijiclick/jev-perp-bot/main/README.md.

27. [PRIMARY] marketmaker.cc reviewed 28 open-source Jev trading projects (Eugen Soloviov, 26 Sep 2026). Its headline "+702% on SOL" came from an ordinary trend rule with Jev switched off: "the model's contribution to them was not tested". Where Jev itself was tested: over three two-hour windows it made 21 decisions, had 10 pretend fills and ended +$3.91 after fees, against +$14.33 for a simple momentum rule; asked to call the next day's direction on 1,027 dates it was right 35.93% of the time against 42.55% for a simple baseline. Conclusion: "We have no confirmation that ready-made Jev bots earn reliably in live trading." The site promotes its own trading software. Source: https://marketmaker.cc/en/blog/post/jev-bots-three-year-profitability/.

28. [PRIMARY] "Jev on Kalshi: what worked, what didn't" (Ryan Frigo, measurements of 25 Sep 2026). Jev priced 601 prediction markets that settled after its build date. Its error score was 0.209 against 0.157 for the market's own price (lower is better), and "trading the disagreements lost at every threshold" (526 pretend trades, minus $17.39). His summary: "It's a good text classifier. It's a bad pricer." He states the inputs are not published, so others cannot rerun it. Source: https://raw.githubusercontent.com/ryanfrigo/kalshi-ai-trading-bot/main/docs/JEV.md.

29. [PRIMARY] Two Polymarket bots built on Jev place real orders by default but publish no results. One says in its own README: "Edge ≠ profit." Sources: https://raw.githubusercontent.com/markusbug/jevymarket/main/README.md and https://raw.githubusercontent.com/badmike/jevmarket/main/README.md.

30. [PRIMARY] Independent tests of Jev on money-like decisions outside trading. In a poker test (17 Sep 2026) it matched the mathematically correct play in 63% of 30 spots and, told the opponent held a winning flush, still bet everything five times out of five. Source: https://backnotprop.com/blog/jev-poker/. An evaluation firm found Jev's confidence numbers were the most accurate of twelve systems on one task and the least accurate on another: "a calibration measured on one task did not hold on the other" (6 Oct 2026). Source: https://www.vals.ai/blogs/independent-evaluation-of-jev. This matters because the TikTok prompt sizes bets from Jev's confidence number.

31. [PRIMARY] The maker's own documentation says Jev "struggles with tasks that require numeric precision" and "is not a calculator". Its launch post does not mention trading, markets, investing or profit in the text I extracted. Sources: https://docs.typesafe.ai/model-jaggedness/jev-1.13 and https://typesafe.ai/blog/introducing-system-one-models-and-jev.

32. [PRIMARY] A second promotional X article, "The Most Powerful AI Trading Bot Possible (Opus 5.5 + Jev)" by @milesdeutscher (29 Sep 2026), uses the same brain-plus-Jev split as the TikTok prompt. It shows a screenshot labelled "My Trading Bot live" but states no profit or loss figure. It says: "Without a good strategy, you're just automating losses." It ends by sending readers to the author's paid-community page for "the full mega prompt". Source: copy at https://youmind.com/landing/x-viral-articles/opus-jev-trading-bot [the copy is SECONDARY].

33. [PRIMARY] GitHub lists jev-trader with 3,166 stars today (created 16 Sep 2026, last change 13 Oct 2026) and dozens of Jev trading-bot projects; in the 18 whose READMEs I read, none publishes a real-money profit record. Stars measure attention, not results. Source: GitHub search API, 2 Dec 2026.

### D. AI models trading with real money

34. [PRIMARY] The organiser of the best-known real-money contest states its conclusion on its home page today: "The current generation of LLMs are shockingly bad at navigating financial markets. They've read vast amounts of financial text, but struggle with even the simplest investing tasks, showing minimal signs of improvement between releases." Nof1 is an AI lab that says it is building its own trading models. Source: https://nof1.ai/, read 2 Dec 2026.

35. [SECONDARY] Alpha Arena Season 1 (18 Oct to 3 Nov 2025, 17 days). Six AI models each traded $10,000 of real money in crypto perpetual futures on Hyperliquid with no human help. Final results: Qwen3 Max +22.3%, DeepSeek Chat V3.1 +4.89%, Claude Sonnet 4.5 -30.81%, Grok 4 -45.3%, Gemini 2.5 Pro -56.71%, GPT-5 -62.66%. Sources: https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results (4 Nov 2025, updated 4 Aug 2026); https://yellow.com/learn/ai-models-real-money-trading-test (15 Sep 2026); https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/; https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/ (4 Nov 2025).

36. [CALCULATED] Taken together the six accounts ended about 28% down: 22.3 + 4.89 - 30.81 - 45.3 - 56.71 - 62.66 = -168.29 percentage points across six equal accounts, which is -$16,829 on $60,000.

37. [SECONDARY] Detail on Season 1: win rates were 25% to 30% for every model; Gemini placed 238 trades and Claude 38; the winner Qwen paid $1,654 in trading costs (Yellow.com, 15 Sep 2026). The organiser said the models were deliberately given only price numbers and that these models "do not handle numerical time series data well" (ForkLog, 4 Nov 2025). The organiser says all trades were public; I could not open the organiser's results site to check.

38. [SECONDARY] Alpha Arena Season 1.5 (about 19 Nov to early Dec 2025, about two weeks, US stocks, eight models). The organiser's post said the "Mystery Model (a.k.a GROK 4.20) is the winner, up 12% on avg" and "made money in all four competitions". ForkLog adds: "As of December 8, only Grok 4.2 remains profitable, while other models are recording losses." Per-model figures differ between the secondary reports I read, so I do not give them. Sources: https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/ and https://forklog.com/en/new-season-of-ai-trading-tournament-kicks-off/.

39. [NOT CONFIRMED] Any Alpha Arena season after December 2025. Three searches found none. The results site alphaarena.ai refused automated reading.

40. [PRIMARY] "Can AI Make Money in Crypto? Measuring the Gap from Backtests to Real Markets" (arXiv 2609.34510, 28 Sep 2026). University authors took AI trading methods through backtest, then exchange paper trading (4 Jun to 21 Sep 2026), then real money on the OKX exchange (24 Aug to 21 Sep 2026, four weeks), paying real fees. Real-money result: "Only one of the four methods is profitable, and none outperforms the Bitcoin Buy&Hold. The median return across the four methods is -0.56%, despite the market gaining 11.63%". The one that gained was the chat-model method (Qwen, +3.72%). Three of the four did worse with real money than in paper trading, and the gap between intended and achieved prices grew nearly six times. In paper trading all six chat-model and agent methods had gained. Source: https://arxiv.org/abs/2609.34510 and full text at https://arxiv.org/html/2609.34510v1.

41. [VENDOR-CLAIM] Wallet V, a crypto wallet company, published figures for 688 AI trading agents set up by its users on Hyperliquid and Aster over two months: "42 percent of agents recorded a profit and loss balance of zero or higher". So 58% lost [CALCULATED: 100 - 42]. Source: press release carried at https://decrypt.co/371141/wallet-v-launches-public-performance-benchmark-for-ai-trading-agents-on-hyperliquid-and-aster (2026).

42. [VENDOR-CLAIM] Hygentra, a company building trading agents, reported a six-month test (Feb to Aug 2026) of four agents: three had a small positive average result per trade (+0.836%, +0.062%, +0.028%) and one a negative one (-0.043%), after a 0.09% fee. Only 18% of positions were real orders; the rest were simulated. The company says it released the trade records. This is the longest positive AI-agent record I found and it is mostly pretend trading reported by the company itself. Source: https://coinstats.app/news/61ed071f569714b1f537bc894155f040dd8c5efe363b1bb9362730be2800650c_Hygentra-AI-Trading-Agents-Kept-975-of-Losses-by-Value-Within-Limits/ (28 Oct 2026). I did not read the company's own report or data.

43. [PRIMARY] Two individual diaries with real money. An AI bot given $100 on Hyperliquid for 26 days and 14 trades: "Yes, my actual trading P&L is negative. The account is up 112% because of LP fees from a meme token" (27 Feb 2026). Source: https://dev.to/xqliu/26-days-of-ai-trading-14-trades-3-system-rewrites-and-one-expensive-lesson-4ai9. A prediction-market account run by an AI agent and its owner publishes its own verdict: "NO MEASURED EDGE (n=55 forward trades; won 58% vs. 60% implied", with net realised result of minus $156.59 over 200 settled markets (2 Oct 2026). It notes others cannot check it without the account. Source: https://raw.githubusercontent.com/ryanfrigo/kalshi-ai-trading-bot/main/docs/TRACK_RECORD.md.

### E. Academic tests of AI trading agents

44. [PRIMARY] FINSABER (arXiv 2505.07078, first posted 11 May 2025, latest version 26 Jun 2026): over two decades and more than 100 stocks, "previously reported LLM advantages deteriorate significantly"; the AI strategies were too cautious in rising markets and "overly aggressive in bear markets, incurring heavy losses". Backtest. Source: https://arxiv.org/abs/2505.07078.

45. [PRIMARY] StockBench (arXiv 2510.02209, 2 Oct 2025): "most models struggle to outperform the simple buy-and-hold baseline, while some models demonstrate the potential to achieve higher returns". Simulated, multi-month. Source: https://arxiv.org/abs/2510.02209.

46. [PRIMARY] AI-Trader (arXiv 2512.10971, 1 Dec 2025): six AI models across US stocks, Chinese stocks and crypto with live data: "most agents exhibiting poor returns and weak risk management". Source: https://arxiv.org/abs/2512.10971.

47. [PRIMARY] LiveTradeBench (arXiv 2511.03628, 5 Nov 2025): 21 AI models for 50 days on live prices: being a top-rated chat model does "not imply superior trading outcomes"; "some LLMs effectively leverage live signals". The abstract does not say real money was used. Source: https://arxiv.org/abs/2511.03628.

48. [PRIMARY] "LLM Trading Agents Earn Beta, Not Alpha" (arXiv 2611.19530, 14 Nov 2026): in 91 runs of six models, "no alpha was significant", market direction "accounted for a median 78% of the return", and "the decisions did no better than random stocks of the same sector". Two runs of the same model differing only in a random setting ended 5.2 points apart on average. It also found the agents "carried out rules reliably". Source: https://arxiv.org/abs/2611.19530.

49. [PRIMARY] "The Only Edge Was Memorized in Training" (arXiv 2611.22177, 17 Nov 2026): across five models, "no agent beat the simple bets"; one model called 59.2% of events correctly before its training cut-off date and 53.3% after it. Source: https://arxiv.org/abs/2611.22177.

50. [PRIMARY] "What survives honest evaluation?" (arXiv 2608.27734, 27 Aug 2026): with costs included and with the number of attempts counted, the test "certifies passive benchmarks" and "rejects every LLM-discovered strategy". Source: https://arxiv.org/abs/2608.27734.

51. [PRIMARY] An audit of 91 research papers on AI trading (arXiv 2611.18934, 13 Nov 2026): of the 75 with a trading test, "51% deduct no trading costs"; the median test lasts 12 months; "just five papers" combine costs, a guard against the model already knowing the answers, and a count of attempts. Source: https://arxiv.org/abs/2611.18934.

52. [PRIMARY] A test built around Jev's question format (arXiv 2611.10414, 7 Nov 2026): the model's reading of news matched the market's reaction only weakly, and "At a weekly horizon, the confirmatory test detects no rank information over code-only features". Source: https://arxiv.org/abs/2611.10414.

53. [PRIMARY] PolyBench (arXiv 2604.14199, 3 Apr 2026): seven AI models on one week of recorded prediction-market data: "only two of seven models achieve positive financial returns ... while the remaining five incur losses despite uniformly high stated confidence". Simulated execution. Source: https://arxiv.org/abs/2604.14199.

54. [PRIMARY] On the prompt's nightly "rewrite itself" loop: a deployed self-revising trading agent on a paper account (arXiv 2610.26662, 19 Oct 2026) reports that the human later "removed 11 of the 19 rules the agent had added on its own", and that the worst incidents "passed every gate; the operator found them by hand". Source: https://arxiv.org/abs/2610.26662.

### F. Base rates for ordinary individuals

55. [PRIMARY] Brazil, day traders in futures. Of all individuals who began day trading between 2013 and 2015 and kept going for at least 300 days, "97% of them lost money, only 0.4% earned more than a bank teller (US$54 per day)", and the authors "find no evidence of learning by day trading". Chague, De-Losso and Giovannetti, University of Sao Paulo working paper 2019_47. Source: https://ideas.repec.org/p/spa/wpaper/2019wpecon47.html.

56. [PRIMARY] Brazil, day traders in shares. Of "all 98,378 individuals who started to day-trade stocks in Brazil between 2013 and 2016 ... only 127 individuals presented an average daily gross profit higher than R$ 100 for more than 300 days." That is 0.13% [CALCULATED: 127 / 98,378]. Chague and Giovannetti, Brazilian Review of Finance 18(3), 5 Sep 2020. Source: https://periodicos.fgv.br/rbfin/article/view/81949.

57. [PRIMARY] Taiwan, day traders 1992 to 2006. "In the average year, 360,000 individuals engage in day trading. While about 13% earn profits net of fees in the typical year, the results of our analysis suggest that less than 1% of day traders (1,000 out of 360,000) are able to outperform consistently." So 87% lose in a typical year, and a small skilled group does exist: the top 500 earned 28.1 bps a day after costs. Barber, Lee, Liu and Odean, authors' copy dated May 2011 (published in the Journal of Financial Markets, 2014). Source: https://faculty.haas.berkeley.edu/odean/papers/Day%20Traders/Day%20Trading%20Skill%20110523.pdf.

58. [SECONDARY] Taiwan, all individual investors. Their combined portfolio "suffers an annual performance penalty of 3.8 percentage points"; "Virtually all individual trading losses can be traced to their aggressive orders"; institutions gain 1.5 points a year. Barber, Lee, Liu and Odean, Review of Financial Studies, 2009. Source: abstract as indexed at https://api.openalex.org/works?search=Just+How+Much+Do+Individual+Investors+Lose+by+Trading (publisher page blocked).

59. [PRIMARY] India, the securities regulator's own count. "93% of over 1 crore individual F&O traders incurred average losses of around ₹2 lakh per trader (inclusive of transaction costs)" over three years; "Only 1% of individual traders managed to earn profits exceeding ₹1 lakh". On the other side, "Most of the profits were generated by larger entities that used trading algorithms, with 97% of FPI profits and 96% of proprietary trader profits coming from algorithmic trading." (1 crore is 10 million; FPI means foreign funds.) SEBI press release, 23 Sep 2024. Source: https://www.sebi.gov.in/sebi_data/attachdocs/sep-2024/1727086965496.pdf.

60. [PRIMARY] Crypto, the Bank for International Settlements. Using data on crypto trading app users in 95 countries from Aug 2015 to Dec 2022: "In nearly all economies in our sample, a majority of investors probably lost money on their bitcoin investment. The median investor would have lost $431 by December 2022, corresponding to almost half of their total $900 in funds invested"; with monthly buying, "over four fifths of users would have lost money". This is an estimate from app downloads, and it is measured at the low point of December 2022. BIS Bulletin 69, 20 Feb 2023. Source: https://www.bis.org/publ/bisbull69.htm and its PDF.

61. [PRIMARY] UK and EU leveraged trading (CFDs). FCA, 6 Dec 2016: "82% of clients lost money on these products". ESMA, March 2018: "74-89% of retail accounts typically lose money on their investments, with average losses per client ranging from €1,600 to €29,000." FCA, 19 Nov 2026: "approximately 80% of customers lose money when investing in them." Sources: https://www.fca.org.uk/news/press-releases/fca-proposes-stricter-rules-contract-difference-products; https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors; https://www.fca.org.uk/news/press-releases/geordie-shore-star-illegal-finfluencer-sentenced-promoting-high-risk-investments-social-media.

62. [PRIMARY] The loss percentages UK brokers must publish, as shown on their own home pages today: IG "70% of retail investor accounts lose money"; CMC Markets "69%"; Capital.com "69%". Sources: https://www.ig.com/uk, https://www.cmcmarkets.com/en-gb/, https://capital.com/en-gb, read 2 Dec 2026.

63. [PRIMARY] UK rules on crypto. The FCA banned the sale of crypto derivatives to retail consumers (announced 6 Oct 2020), estimating consumers "will save around £53m". Its consumer page (updated 29 Jan 2026) says: "if you decide to invest in crypto then you should be prepared to lose all the money you have invested" and that compensation scheme cover is "highly unlikely". Sources: https://www.fca.org.uk/news/press-releases/fca-bans-sale-crypto-derivatives-retail-consumers and https://www.fca.org.uk/consumers/cryptoassets.

64. [SECONDARY] Prediction markets, which the X article names as a place where "retail can actually run this today". A London Business School and Yale study of Polymarket (2023 to 2025 data) found 3.5% of traders take over 30% of profits, market makers earned about $11,830 per account on average, and "roughly 67% of users end up financing the gains of a small minority". Source: https://www.kucoin.com/news/flash/polymarket-study-reveals-3-5-of-traders-capture-majority-of-profits (27 Apr 2026). [SEARCH-EXTRACT] Other counts of losing Polymarket accounts range from 69.2% (Galaxy Research, 2.9 million accounts) to 84.1%.

65. [NOT CONFIRMED] A regulator or peer-reviewed figure for the share of crypto trading bot users who profit. I found none. A widely repeated "73% fail within six months" figure had no original source that I could find [SEARCH-EXTRACT].

66. [PRIMARY] The US derivatives regulator's warning on trading bots, as its page reads today: "Don't believe the scammers. SI technology can't predict the future or sudden market changes." It describes one bot scheme that "guaranteed at least a 10 percent monthly return" and took more than $1.7 billion from at least 23,000 people. Source: https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/AITradingBots.html (the page as served today is titled "SI Won't Turn Trading Bots into Money Machines").

### G. How results reach social media (evidence only)

67. [PRIMARY] A study of a social network linked to real trading accounts found: "A trader's good short-term performance causes them to contact others", and "This pattern of communication supports active trading, even though the network reveals the low success rate of retail traders." Heimer and Simon, Federal Reserve Bank of Cleveland Working Paper 15-22, 19 Oct 2015. Source: https://www.clevelandfed.org/publications/working-paper/wp-1522-facebook-finance-social-interaction-investing (abstract text read via the OpenAlex index).

68. [PRIMARY] In this very case a pretend run was passed along as live. The launch post says "executes real trades"; its own video says "dry run" and "sim" (findings 3 and 5). The X article then calls it "a live market making bot" and "the existence proof" (finding 10), and the TikTok prompt repeats "81 milliseconds" from one example row (finding 9).

69. [PRIMARY] Regulators describe the same pattern. FCA, 24 Apr 2026: some finfluencers "use the pretence of a lavish lifestyle, often falsely, to promote success"; in one week it found 1,267 illegal financial adverts that reached at least 2,338,372 UK accounts. Source: https://www.fca.org.uk/news/press-releases/fca-spearheads-global-action-stop-illegal-finfluencers. CFTC: the operator of the bot scheme in finding 66 "created fake customer accounts and balances using MetaTrader demo accounts".

70. [PRIMARY] Headline numbers can come from something other than the trading. The $100 AI bot diary reports an account "up 112%" while "my actual trading P&L is negative" (finding 43). The "+702% on SOL" headline came from a rule with Jev switched off (finding 27). A three-month bot diary says: "the balance going from 23.29 to 38.97? That's mostly me depositing more money. Not bot profits", reports "roughly break-even. Not profitable", and then lists its planned income as writing, exchange sign-up links and a paid signal channel. Source: https://dev.to/maymay5692/-3-months-running-a-33-crypto-trading-bot-here-are-the-actual-numbers-3b59 (26 Mar 2026).

71. [PRIMARY] Losses do get posted when they are funny. The most-liked Jev trading post I read is the loss post in finding 23 (24,148 likes), against 5,160 for the launch post and 3,423 for the promotional article's post. Source: X embed service, 2 Dec 2026.

72. [PRIMARY] An EU regulator study of 235 million social media posts matched to real trades (ESMA, 13 Oct 2026) finds "a significant relationship between social media interactions and both retail investor outcomes and behaviour". It does not measure who posts wins and who stays silent. Source: https://www.esma.europa.eu/sites/default/files/2026-10/ESMA50-801628861-4601_-_TRV_risk_article_-_Social_media_and_retail_trading_behaviour.pdf.

### Table 1. Every bot result found

| # | Item | Real money or pretend | How long | Trades | After fees, gas, slippage | Can an outsider check it | Who reports it and what they sell | Result |
|---|---|---|---|---|---|---|---|---|
| 1 | jev-trader demo video, 16 Sep 2026 | Pretend (dry run) | 9 min 32 s | 1,856 calls | No gas counted | Video only; server now offline | Author, labelled Monad on X | Lost 115.3 MON (5.28%), about $2.53 |
| 2 | jev-trader public server, Sep to Oct 2026 | Pretend (dry run; README says mock model) | Unknown | About 3 per second | No gas counted | Was public; now 404 | Same author; a critic's notes | No profit claimed; third party says "lost more than 300%" in 14 hours |
| 3 | jev-trader with real money | Not confirmed to exist | n/a | n/a | n/a | No wallet published | n/a | No record found |
| 4 | "jevons" critique | Pretend (dry run) | n/a | n/a | Models costs | Code public | Individual developer | Claims no profit; says original fills are unrealistic |
| 5 | jev-trade.com (Hyperliquid copy) | Play money (testnet); today mock model, trading switched off | History ends 17 Sep 2026 | Not stated | n/a | Status feed public | Individual developer | No profit figure |
| 6 | "17 Days with Jev" (Towards AI) | Real, small account | 17 days | 15 (Jev), 49 (other AI) | Not confirmed | No | Individual building a bot in public | Jev lost 1.78%; other AI lost 0.75% (snippet only) |
| 7 | Reddit post via OneBullEx | Pretend $100,000 | About 24 hours | 731 | Yes ($1,650 fees) | No | Anonymous; relayed by a crypto exchange | Lost $3,150 (3.15%); 21% of trades won |
| 8 | @MoonGotchi post | Says real | "an evening and morning" | Not stated | Not stated | No | Individual | Says lost $31,680; unverified |
| 9 | @abolbuild post | Says $10,000 | Not stated | Not stated | Not stated | No | Individual | No result shown |
| 10 | dijiclick jev-perp-bot | Old-price test and testnet | 8 coins, several time frames | Many runs | Yes | Code public, can be rerun | Individual developer | Minus 17 bps per trade; "No skill" |
| 11 | marketmaker.cc review of 28 projects | Pretend | 3 two-hour windows; 1,027 dates | 21 decisions, 10 fills | Yes | Code and versions public | Engineer's site promoting its own trading software | Jev +$3.91 vs +$14.33 simple rule; direction 35.93% vs 42.55% baseline |
| 12 | Jev on Kalshi (ryanfrigo) | Pretend trades on real settled markets | 1 week of markets | 601 markets, 526 trades | Prices at market | No (inputs not published) | Open-source toolkit author | Worse than market price; lost at every threshold |
| 13 | ryanfrigo live account (AI agent plus manual bets) | Real | To 2 Oct 2026 | 55 scored; 200 settled | Yes | No ("cannot reproduce") | Same author | "NO MEASURED EDGE"; minus $156.59 |
| 14 | Alpha Arena Season 1 | Real, $10,000 each | 17 days | 38 to 238 per model | Yes | Organiser says trades public; site refused me | Nof1, an AI lab building trading models | 2 of 6 gained (+22.3%, +4.89%); 4 lost 31% to 63% |
| 15 | Alpha Arena Season 1.5 | Reported real, $10,000 each | About 2 weeks | Not stated | Yes | Same | Nof1 | Winner about +12%; others in loss by 8 Dec 2025 |
| 16 | arXiv 2609.34510 real-money stage | Real, OKX | 4 weeks | Not stated | Yes | Code open; university authors | Academics | 1 of 4 gained (+3.72%); none beat bitcoin (+11.63%) |
| 17 | arXiv 2609.34510 paper-trading stage | Pretend on exchange | 3.5 months | Not stated | Fees modelled | Code open | Academics | All 6 chat-model and agent methods gained (median +13.2%); 6 of 8 older methods lost |
| 18 | Wallet V benchmark | Users' real accounts (reported) | 2 months | 688 agents | Presumably | Aggregate only | Wallet company press release | 42% at break-even or better; 58% lost |
| 19 | Hygentra study | 82% pretend, 18% real | 6 months | Not stated | 0.09% fee | Company says records released; not read | Company building trading agents | 3 of 4 agents slightly positive per trade |
| 20 | dev.to $100 AI bot | Real $100 | 26 days | 14 | Yes | No | Individual blogger | Trading result negative |
| 21 | Jev Polymarket bots (two) | Real by default | n/a | n/a | n/a | No results published | Individual developers | "Edge ≠ profit"; no record |
| 22 | PolyBench, StockBench, AI-Trader, LiveTradeBench, 2611.19530 | Pretend or live-price simulation | 1 week to multi-month | Thousands of decisions | Mostly | Papers and code | Academics | Most models lose or fail to beat buy-and-hold; a few do well |

### Table 2. Base rates for individuals

| Source | Who | Period | Share losing | Checkable |
|---|---|---|---|---|
| Chague, De-Losso, Giovannetti | Brazilian futures day traders who lasted 300+ days | 2013 to 2015 starters | 97% | University working paper, full population data |
| Chague, Giovannetti | 98,378 Brazilian share day traders | 2013 to 2018 | 99.87% failed to average R$100 a day over 300 days | Peer-reviewed journal |
| Barber, Lee, Liu, Odean | About 360,000 Taiwanese day traders a year | 1992 to 2006 | 87% a year; under 1% win consistently | Peer-reviewed; exchange data |
| SEBI | Over 10 million Indian individual derivatives traders | Apr 2021 to Mar 2024 | 93% | Regulator |
| BIS Bulletin 69 | Crypto app users, 95 countries | Aug 2015 to Dec 2022 | A majority; over four fifths with monthly buying | Central bank body; estimate |
| FCA, ESMA | Retail CFD accounts | 2016 to 2026 statements | 74% to 89%; "approximately 80%" | Regulators |
| IG, CMC, Capital.com | Their own UK retail accounts | Today | 69% to 70% | Mandatory broker disclosure |
| LBS and Yale (via KuCoin) | Polymarket users | 2023 to 2025 | About 67% fund the winners | Academic paper, read second-hand |
| Wallet V | 688 user-configured AI trading agents | 2 months in 2026 | 58% | Company claim |

I found no record that an outsider can check of a Jev-driven or AI-driven crypto bot that was profitable after costs with real money for three months or more; the real-money AI records that exist ran 17 days to about four weeks, and the only six-month study was mostly simulated and published by the company that ran it.

## What I could not confirm

- Whether jev-trader was ever run with real money, and with what result. No wallet or transaction was published that I could find.
- The original source of "428 MON per hour" and "3.5 bps". I could only rebuild them from jev-trader's own example numbers.
- The full text of "17 Days with Jev" (host blocked): its date, account size and whether the 1.78% loss is after fees.
- The Reddit post behind finding 22 (host blocked) and the $31,680 loss in finding 23.
- Alpha Arena's official figures on the organiser's own results site (it refused automated reading), per-model results for Season 1.5, and whether any season ran in 2026.
- The underlying data for the Wallet V and Hygentra claims.
- The outcome of the "$10,000" run in finding 24.
- The Polymarket study itself and the full Brazilian paper (hosts blocked); I relied on a summary and on the abstract page.
- Any regulator or peer-reviewed loss rate specific to people who use crypto trading bots.

## What would change this picture

- A public wallet address or read-only exchange statement for a Jev-driven or other AI-driven bot showing three months or more, a few hundred trades or more, losing stretches included, with fees, gas and funding taken off, that anyone can inspect.
- An independent test, fixed in advance, in which the same rules with Jev beat the same rules without Jev on new data after costs.
- A real-money contest such as Alpha Arena running for months with the same model staying ahead across seasons, and its organiser withdrawing the statement in finding 34.
- A regulator or peer-reviewed study showing that individuals who use such agents come out ahead.
- Evidence that jev-trader's author ran it live and published the wallet.

## Sources

How I read things: public pages with curl; X posts and the demo video through X's own embed and media hosts; public README files through raw.githubusercontent.com; repository names and star counts through the GitHub search API; arXiv abstracts through arXiv's own API. I ran no third-party code and used all 16 web searches allowed.

Refused or unreachable today, not retried: alphaarena.ai (bot check, HTTP 429), papers.ssrn.com, academic.oup.com, sciencedirect.com, cepr.org, bloomberg.com, beincrypto.com, techflowpost.com, laikalabs.ai (all HTTP 403), api.github.com for single repositories (403), jevons.fly.dev (no connection). Not attempted because listed as blocked: pub.towardsai.net, reddit.com, github.com web pages.

jev-trader and its critique
- `/home/user/jarrodwatts/jev-trader` (README.md, SPEC.md, CLAUDE.md, .env.example, src/, web/), commit d6254bf, 13 Oct 2026
- https://x.com/jarrodwatts/status/2100356151468585346 (16 Sep 2026), read via https://cdn.syndication.twimg.com/tweet-result?id=2100356151468585346&token=a
- https://video.twimg.com/amplify_video/2100355999064379392/vid/avc1/1812x1080/GZCpxi1k16gkuJyS.mp4
- https://jev-trader-production.up.railway.app/ and https://jev-trader.vercel.app/ (2 Dec 2026)
- https://raw.githubusercontent.com/russellromney/jevons/main/README.md, CONTRAST.md, SPEC.md, LAUNCH.md (17 to 18 Sep 2026)
- https://youmind.com/landing/x-viral-articles/jev-hft-trading-system (copy of the X article of 19 Sep 2026); post text via https://cdn.syndication.twimg.com/tweet-result?id=2101311813908652069&token=a
- https://hermes-ai.net/jev/case/2100356151468585346/
- https://aiskill.market/blog/jev-trader-high-frequency-perp-bot

Other Jev results
- https://www.onebullex.com/explore/can-jev-trade-crypto-live-bot-risk-checks (21 to 22 Sep 2026)
- https://pub.towardsai.net/17-days-with-jev-i-put-a-sub-second-system-one-ai-on-a-real-trading-account-c851c8eba1a1 (search extract only)
- https://cdn.syndication.twimg.com/tweet-result?id=2101320141065609294&token=a (@MoonGotchi, 19 Sep 2026)
- https://cdn.syndication.twimg.com/tweet-result?id=2100523868913807410&token=a (@abolbuild, 17 Sep 2026); https://echai.ventures/jev?category=Trading
- https://raw.githubusercontent.com/aowang-ai/jev-trade/main/README.md; https://www.jev-trade.com/llms.txt; https://bot.jev-trade.com/
- https://raw.githubusercontent.com/dijiclick/jev-perp-bot/main/README.md (20 Sep 2026)
- https://marketmaker.cc/en/blog/post/jev-bots-three-year-profitability/ (26 Sep 2026); https://jev-bots-bench.marketmaker.cc/
- https://raw.githubusercontent.com/ryanfrigo/kalshi-ai-trading-bot/main/docs/JEV.md (25 Sep 2026) and docs/TRACK_RECORD.md (2 Oct 2026)
- https://raw.githubusercontent.com/markusbug/jevymarket/main/README.md; https://raw.githubusercontent.com/badmike/jevmarket/main/README.md
- https://backnotprop.com/blog/jev-poker/ (17 Sep 2026); https://www.vals.ai/blogs/independent-evaluation-of-jev (6 Oct 2026)
- https://docs.typesafe.ai/model-jaggedness/jev-1.13; https://typesafe.ai/blog/introducing-system-one-models-and-jev (15 Sep 2026)
- https://youmind.com/landing/x-viral-articles/opus-jev-trading-bot (copy of the X article of 29 Sep 2026)

AI models with real money
- https://nof1.ai/ (2 Dec 2026)
- https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results; https://yellow.com/learn/ai-models-real-money-trading-test; https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/
- https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/; https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/; https://forklog.com/en/new-season-of-ai-trading-tournament-kicks-off/
- https://arxiv.org/abs/2609.34510 and https://arxiv.org/html/2609.34510v1
- https://decrypt.co/371141/wallet-v-launches-public-performance-benchmark-for-ai-trading-agents-on-hyperliquid-and-aster
- https://coinstats.app/news/61ed071f569714b1f537bc894155f040dd8c5efe363b1bb9362730be2800650c_Hygentra-AI-Trading-Agents-Kept-975-of-Losses-by-Value-Within-Limits/
- https://dev.to/xqliu/26-days-of-ai-trading-14-trades-3-system-rewrites-and-one-expensive-lesson-4ai9; https://dev.to/maymay5692/-3-months-running-a-33-crypto-trading-bot-here-are-the-actual-numbers-3b59

Academic tests
- https://arxiv.org/abs/2505.07078; https://arxiv.org/abs/2510.02209; https://arxiv.org/abs/2511.03628; https://arxiv.org/abs/2512.10971
- https://arxiv.org/abs/2611.19530; https://arxiv.org/abs/2611.22177; https://arxiv.org/abs/2608.27734; https://arxiv.org/abs/2611.18934
- https://arxiv.org/abs/2611.10414; https://arxiv.org/abs/2604.14199; https://arxiv.org/abs/2610.26662

Base rates and regulators
- https://ideas.repec.org/p/spa/wpaper/2019wpecon47.html; https://periodicos.fgv.br/rbfin/article/view/81949
- https://faculty.haas.berkeley.edu/odean/papers/Day%20Traders/Day%20Trading%20Skill%20110523.pdf
- https://www.sebi.gov.in/sebi_data/attachdocs/sep-2024/1727086965496.pdf
- https://www.bis.org/publ/bisbull69.htm; https://www.bis.org/publications/bulletin-69-crypto-shocks-and-retail-losses.pdf
- https://www.fca.org.uk/news/press-releases/fca-proposes-stricter-rules-contract-difference-products; https://www.fca.org.uk/firms/contracts-for-difference; https://www.fca.org.uk/news/press-releases/fca-bans-sale-crypto-derivatives-retail-consumers; https://www.fca.org.uk/consumers/cryptoassets
- https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors
- https://www.ig.com/uk; https://www.cmcmarkets.com/en-gb/; https://capital.com/en-gb
- https://www.kucoin.com/news/flash/polymarket-study-reveals-3-5-of-traders-capture-majority-of-profits
- https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/AITradingBots.html

Social media
- https://www.clevelandfed.org/publications/working-paper/wp-1522-facebook-finance-social-interaction-investing
- https://www.fca.org.uk/news/press-releases/fca-spearheads-global-action-stop-illegal-finfluencers (24 Apr 2026); https://www.fca.org.uk/news/press-releases/geordie-shore-star-illegal-finfluencer-sentenced-promoting-high-risk-investments-social-media (19 Nov 2026)
- https://www.esma.europa.eu/sites/default/files/2026-10/ESMA50-801628861-4601_-_TRV_risk_article_-_Social_media_and_retail_trading_behaviour.pdf (13 Oct 2026)

Raw copies of everything fetched are in `/tmp/claude-0/-home-user-cafe-practice/606e4021-0eab-5b80-a5b1-c5b909d6f569/scratchpad/dec02/live-evidence/` (not in the repository).
