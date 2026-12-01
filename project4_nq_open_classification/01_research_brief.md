# Research brief - what is known about the first minutes of the US session

Written 2026-12-01, after the raw brainstorm (`00_raw_hypotheses.md`) and before touching the data.
Purpose: find out which of H1-H5 the literature already supports, which it contradicts, and
which nobody has tested. Nothing here is proof for NQ 2020-2026. It tells us where to look and
what to be suspicious of.

**How sure each source is:**
- **[paper]** - peer-reviewed or central-bank research. I checked the abstract or summary, not every table.
- **[practitioner]** - trading sites, backtests, indicators. These are hypotheses, not evidence.

---

## 1. Literature by theme

### 1.1 Intraday momentum: the early move predicts the late move

- **Gao, Han, Li, Zhou (2018), "Market intraday momentum", JFE 129(2)** [paper].
  - Data: SPY, 1993-2013.
  - The **first half-hour return, measured from the previous close** (so the overnight gap is
    included), predicts the **last half-hour** return.
  - Predictive R² is 1.6% (R² = the share of the target's variation the predictor explains).
    That looks tiny, but it is large for return prediction.
  - The effect gets **stronger on high-volatility and high-volume days**.
  - Later papers found it in 12 of 16 international markets and in commodity futures.
- **Baltussen, Da, Lammers, Martens (2021), "Hedging demand and market intraday momentum", JFE 142** [paper].
  - Data: more than 60 futures (equities, bonds, commodities, FX), 1974-2020.
  - The rest of the day predicts the last 30 minutes in every asset class.
  - Proposed mechanism: option dealers who are **short gamma** have to hedge *in the direction*
    of the move, which pushes price further. (Gamma = how fast an option's hedge size changes
    as price moves.)
  - The momentum is strongest when dealer gamma is most negative and **not significant on
    positive-gamma days**.
  - The predictability reverts over the following days.

### 1.2 Reversal after a large opening move

- **Grant, Wolf, Yu (2005), "Intraday price reversals in the US stock index futures market:
  A 15-year study", J. Banking & Finance 29(5)** [paper].
  - Data: 1987-2002.
  - **Significant intraday reversals after large price changes at the open**, stronger after
    large *up* opens.
  - After estimated transaction costs, most of the significance disappears.
- **Yu, Rentzler, Wolf (2005), "NASDAQ-100 Index Futures: Intraday Momentum or Reversal?",
  J. Investment Management 3(3)** [paper]. This is your instrument.
  - **Last night's return is mostly followed by reversal.**
  - Yesterday's return is followed by both momentum and reversal.
  - Which one you get depends on the **sign** of yesterday's and last night's returns and on
    **whether it is a Monday**.
  - The authors say "simple momentum OR reversal" does not hold. The answer is conditional.
- **NY Fed, Boyarchenko, Larsen, Whelan (S&P futures)** [paper].
  - They describe an **"opening reversal"**: negative returns around the 9:30 open that
    continue until about 12:00.
  - It is only weakly related to the overnight move, so it is a separate pattern, not just
    "overnight undone".
  - *Verify the exact wording in the staff report before quoting.*

### 1.3 Overnight versus intraday

- **Lou, Polk, Skouras (2019), "A tug of war: overnight versus intraday expected returns",
  JFE 134(1)** [paper].
  - Single stocks, monthly horizon.
  - Overnight returns continue overnight and intraday returns continue intraday, but the two
    **reverse against each other** ("tug of war").
  - Different investor groups trade at different times of day.
- **Boyarchenko, Larsen, Whelan (2023), "The Overnight Drift", RFS 36(9)** [paper].
  - S&P futures, 1998-2019.
  - The best hour of the whole day was **2:00-3:00 ET, at the European open**, worth about
    3.6-3.7% per year.
  - Explanation: dealers absorb order imbalances from the end of the US session and get paid
    for it overnight.
  - **July 2026 follow-up, "The Disappearing Overnight Drift"**: since 2021 that window is
    roughly **zero**. Extreme closing imbalances have become rarer.
  - **Lesson: a well-documented effect died exactly inside your sample period.**

### 1.4 Opening range breakout (ORB)

- **Zarattini and Aziz, 5-minute ORB on QQQ (2016-2023)** and **Zarattini, Barbon, Aziz, ORB on
  "Stocks in Play"** (stocks with unusual volume) [paper, working papers, SSRN/SFI].
  - Rule: trade in the direction of the first 5-minute candle and continue that way.
  - The backtests look excellent.
  - An independent replication on 5 indices: **gross results reproduce, net results are about
    zero** (spread and slippage left out, no out-of-sample period) [practitioner critique].
- **Zarattini, Aziz, Barbon (2024/25), "Beat the Market", SPY intraday momentum** [paper, working paper].
  - A "noise area" is built from the average intraday move of the last 14 days.
  - Leaving that area counts as a trend-day signal; staying inside means noise.
  - The idea is close to your "quantiles relative to the last XX days".
- **Crabel (1990), opening range breakout; Steidlmayer, Market Profile / initial balance** [practitioner].
  - Source of the "first-hour range" and "range day vs trend day" vocabulary.
  - Never formally tested in the academic literature.

### 1.5 Prior-day levels, stops, round numbers

- **Osler (2000, 2003, 2005), NY Fed staff reports 125 / 150** [paper]. FX, real order data
  from a dealing bank.
  - Stop-losses **cluster just beyond round numbers**: buy stops just above, sell stops just below.
  - When price reaches those clusters, the **trend accelerates** (stops feed the move,
    a "price cascade").
  - Take-profit orders cluster *on* the round numbers and tend to **reverse** the move.
  - Practical rule: price tends to bounce off the level, but **once it breaks through, it runs**.
- **Prior-day high/low as levels in futures**: I found **no rigorous academic test**.
  - The closest is Chung and Bellotti (arXiv 2101.07410), a general framework for
    "bounce vs penetration" at support and resistance, not tested on prior-day levels.
  - Everything else is practitioner material.

### 1.6 Gaps and gap fills

- **No peer-reviewed study of daily opening gap fills in NQ by gap size** found.
  - Practitioner ES study 2002-2004: about **75% of gaps filled during RTH**, with tiny
    samples per size bucket.
  - TradingView NQ indicators claim fill rates by gap size relative to ATR. The method is unverified.
  - **Definitions vary**: a touch of the prior close vs a 50% retrace, the 16:00 vs the
    16:15 close, points vs %. Pick one and write it down.

### 1.7 Day of week

- **Robins and Smith (2016), "No More Weekend Effect", Critical Finance Review** [paper].
  - US stocks, 1926-2014.
  - Monday returns were significantly negative **before 1975**, insignificant after.
  - The effect was already gone by the time the famous papers that documented it came out.
- So the "confirmed upward Monday effect" is **not** a literature finding. Monday shows up
  in the literature only as a **conditioning variable** (Yu, Rentzler, Wolf 2005 on NQ futures).
  Test it, but as an interaction ("does H5 behave differently on Mondays?"), not as a main effect.

---

## 2. H1-H5 against the literature

| Hyp | Your claim (short) | Literature says | Verdict |
|---|---|---|---|
| **H1** | Discovery open (outside prior RTH range) + **low** prior IV → continuation in gap direction, stronger for bigger gaps | Gap-included early return → continuation into the close (Gao). **But** momentum is stronger in **high** vol (Gao) and on **negative-gamma** days (Baltussen). Low-vol / positive-gamma days show no momentum | **Direction supported, the IV condition is backwards vs literature.** "Outside prior range" as the condition: untested |
| **H2** | Open inside prior range → tests the nearer prior extreme | No academic test of prior-day levels. Osler (FX): bounce at the level, run once it breaks | **Untested** |
| **H3** | Open inside prior first-hour range → range day; breakouts revert to the middle | ORB papers say the opposite: early breakouts **continue** (but net results disputed). Market Profile "range day" is practitioner-only | **Contradicted by ORB (weakly)**; the "inside yesterday's first-hour range" condition is untested |
| **H4 / H4B** | Sweep of the overnight (3:00-9:30) / premarket extreme, then back inside → liquidity grab, expansion the other way | Osler: breaking a stop cluster usually **accelerates** (continuation), not reverses. No academic test of "sweep and reclaim" on index futures. The overnight drift literature says the 2-3 am window behaved differently and changed after 2021 | **Untested**, mechanism partly contradicted |
| **H5** | Strong overnight move → fade the open move in gap direction, target gap close | Reversal after large opening moves (Grant et al.), last-night return → reversal in **NQ futures** (Yu et al.), opening reversal (NY Fed), overnight/intraday tug of war (Lou et al.) | **Best-supported**, but data is old (pre-2002/2005), and costs killed most of it |

**H1 vs H5 is the central tension, and the literature has it too.** Gao/Baltussen see
momentum (early move → **late** session). Grant/Yu/NY Fed see reversal (big open → **morning**
session). These may not contradict each other: **the morning reverses, the afternoon continues.**
That is directly testable on your data.

---

## 3. Gaps in the literature - where it gets interesting

Ordered by how promising they look to me (testable with M5 NQ data, logical mechanism, not
already arbitraged in a published paper):

1. **The "outside / inside prior RTH range" condition.** The literature uses the gap *size*
   (return from the close), never *position relative to the prior range*. "Discovery open" vs
   "balance open" as a regime variable for momentum vs reversal: **not found in any paper.**
2. **Horizon split on the same day.** Does a large gap reverse until about 11:00/12:00 and
   then continue into the close? The momentum papers look only at the last 30 min, the
   reversal papers only at the morning. Nobody connects the two on one instrument, one sample.
3. **Prior-day high/low as targets** (H2). Popular with practitioners, **no academic test**
   on index futures. Osler's FX logic gives a clear, testable prediction: touch → bounce more
   often than chance; clean break → acceleration.
4. **Sweep and reclaim of overnight/premarket extremes** (H4/H4B). Pure practitioner (ICT /
   "liquidity grab") vocabulary. **Zero academic evidence either way.** Osler's mechanism
   predicts the *opposite* (continuation), which makes it an honest falsification test: if
   reclaim → reversal shows up beyond the base rate, that is genuinely new.
5. **Low-vol regime as a condition.** The literature says momentum is weak in calm markets.
   The open question: is calm-market behaviour *reversal* (mean reversion inside a range) or
   just *nothing*? A regime split (low / high realized vol) on H1 and H5 answers it.
6. **Post-2020 regime.** Almost every paper ends before 2020. 0DTE options (zero days to
   expiry, now a huge share of SPX/NDX volume) changed dealer gamma intraday. The overnight
   drift already died in 2021-25. **Anything measured on 2020-2026 is new by definition**,
   but also less stable.

---

## 4. Similar ideas on other instruments

| Instrument | Finding | Link to our project |
|---|---|---|
| 60+ futures (bonds, FX, commodities) | Intraday momentum in all asset classes (Baltussen) | Supports H1 direction as a general market mechanism, not NQ-specific |
| Commodity futures | First half-hour predicts last half-hour (follow-ups to Gao) | Same |
| FX (EUR/USD, USD/JPY...) | Stop clusters beyond round numbers → cascades; take-profits → bounces (Osler) | Mechanism for H2/H4 |
| Single US stocks | Overnight/intraday tug of war (Lou, Polk, Skouras) | Supports H5 logic |
| Stocks in Play | 5-min ORB continuation, high volume (Zarattini et al.) | Contradicts H3; volume as an extra condition |
| S&P futures | Overnight drift at 2-3 am ET, gone after 2021 | Warning: effects die; the 3:00 start of your overnight window coincides with the European open |
| XAUUSD (your own project 2) | 8:15-9:00 power predicts the session range | Your own evidence that early-window *activity* carries information about the rest of the day (range, not direction) |

---

## 5. Traps the literature warns about

1. **Costs.** Grant et al. and the ORB replication both show gross edges that vanish net.
   For classification it matters less, but keep it in mind when talking about "edge".
2. **Decay after publication.** Weekend effect (gone after 1975), overnight drift (gone after
   2021). Hence the locked 2024-2026 period.
3. **Tiny R², real effect.** 1.6% R² can be a real, tradeable effect. 60-65% accuracy on a
   55% base rate is a big claim; on a 62% base rate it is nothing.
4. **Definitions decide results.** Gap fill, "strong" move, range day: fix each definition
   *before* looking at the result and write it down.
5. **Conditional effects multiply tests.** H1 × IV regime × gap size × Monday = many tests.
   Hence the multiple-testing correction.
---

## Sources

- Gao, Han, Li, Zhou (2018) - [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:2:p:394-414), [Alpha Architect summary](https://alphaarchitect.com/2014/08/attention-prop-traders-the-first-half-hour-of-trading-predicts-the-last-half-hour/)
- Baltussen, Da, Lammers, Martens (2021) - [EUR repository](https://pure.eur.nl/en/publications/hedging-demand-and-market-intraday-momentum/), [author PDF](https://www3.nd.edu/~zda/intramom.pdf)
- Grant, Wolf, Yu (2005) - [IDEAS](https://ideas.repec.org/a/eee/jbfina/v29y2005i5p1311-1327.html)
- Yu, Rentzler, Wolf (2005) - [JOIM](https://joim.com/article/nasdaq-100-index-futures-intraday-momentum-or-reversal/)
- Lou, Polk, Skouras (2019) - [author PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)
- Boyarchenko, Larsen, Whelan - [Staff Report 917](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf), [Liberty Street 2021](https://libertystreeteconomics.newyorkfed.org/2021/05/the-overnight-drift-in-us-equity-returns), [Liberty Street 2026: The Disappearing Overnight Drift](https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/)
- Zarattini, Barbon, Aziz - [ORB Stocks in Play (IDEAS)](https://ideas.repec.org/p/chf/rpseri/rp2498.html), [Beat the Market (IDEAS)](https://ideas.repec.org/p/chf/rpseri/rp2497.html), [replication critique](https://www.mql5.com/en/blogs/post/776235)
- Osler - [Staff Report 125](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf), [Staff Report 150](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr150.pdf)
- Chung, Bellotti - [arXiv 2101.07410](https://arxiv.org/pdf/2101.07410)
- Robins, Smith (2016) - [IDEAS](https://ideas.repec.org/a/now/jnlcfr/104.00000038.html)
- Gap fill (practitioner) - [mypivots ES gap study](https://mypivots.com/gapfill)
