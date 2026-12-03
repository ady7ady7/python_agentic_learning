# Project 4 brief: classify the rest of the US session from the open, in a way that beats a coin flip

Written 2026-12-03. It follows `00_raw_hypotheses.md`, `01_research_brief.md` and `02_hypotheses_v2.md`. A separate research
repo has already tested these ideas on NQ / SP / DJ / RUT from 2016 to 2024, with 75 features of the open and walk-forward
models. This brief tells you which direction holds up, so the project produces a real result and not a description of noise.

## 1. What is already known (do not spend sessions on these)

The first 30-60 minutes of RTH (path facts such as OTF, BOS / CISD, EU / Asia sweeps, PDH / PDL / PDC touches, retest of
the open, OR5 breaks, HL / LH structure, relative strength) give the following, tested out of sample with a permutation
null:
- **Direction of the rest of the day: nothing.** The best possible model (gradient boosting on every feature, walk-forward)
  scores AUC 0.50. No classification of the same features can do better than that model.
- **"The day's high / low is already in":** looks predictive, but it is **arithmetic**. After a strong window the price sits
  next to the window's extreme. Distance + volatility explain it fully (AUC 0.75-0.81); the shape adds nothing.
- **Close position inside the day's range:** also mostly arithmetic, because the day's range contains the window.
- **Open types are stable** (k-means fitted on 2016-21 and on 2022-24 gives the same groups, ARI ~0.7). They are good for
  *describing* the day, not for *predicting* it.
- **What IS predictable: how much the market will move in the rest of the session.** Out-of-sample R² of log(rest-of-day
  range) is 0.25-0.29 and positive in every test year. The gain over window volatility alone comes from **context**: the
  typical volatility for that minute (noise band), FOMC days, VIX level, VIX9D / VIX, gap size, yesterday's efficiency.

**So the project is:** *at 10:00 / 10:30 ET, classify the rest of the NQ session as calm / normal / explosive, and prove the
classifier beats simple baselines out of sample.* Path / shape features of the open are allowed as candidates. Your
own test of whether they add anything is part of the result.

## 2. Target (the label)

- Day = RTH 09:30-15:59 ET. Skip early-close days (fewer than ~350 minute bars) and days without a 09:30 bar.
- Window W = 30 or 60 minutes. The decision is taken at the window close.
- **Expected move** sigma(t) = mean over the previous 14 days of |close(t) / open - 1| at minute t (noise band). It is the
  volatility you expect at that time of day.
- **Rest-of-day range** = (max high - min low from the window close to 15:59) / open / sigma(15:59). Use the log of it.
- **Label** = third of that log-range versus the *previous* 250 days (rolling quantiles, shifted by one day, so there is no
  look-ahead): `calm` / `normal` / `explosive`.
- Do not use a full-day range or a full-day close position as the target. Both contain the window itself (arithmetic).

## 3. Features (all known at the decision time)

| Group | Features | Expected value |
|---|---|---|
| **B. Window volatility** (baseline) | window range / sigma(W), realised vol of m1 returns, its ratio to the same window's 20-day mean | strong |
| **A. Context** (pre-open) | gap / ATR14, gap / sigma, open vs PD range (above / inside / below), overnight range / PD range, overnight tick-volume ratio, PD range / ATR, PD efficiency (|net| / path), VIX previous close, VIX 252-day percentile, VIX9D / VIX, FOMC / CPI / NFP flags, weekday | adds +0.06-0.07 R² over B |
| **C. Shape** (your booleans) | OTF m5 / m15, retest of the open, both OR5 sides broken, PDH / PDL touched, hi_first, efficiency, number of open crosses | ~0 over A + B (check it yourself) |

VIX: use the **previous close** only. Same-day 0DTE IV at 10:00 is allowed only if the decision is taken after 10:00.

## 4. Baselines (every model must beat these)

- **B0 climatology**: always predict the class frequencies (1/3 each). It shows what "no information" looks like.
- **B1 window volatility only**: group B.
- **B2 your existing range model** (`predict_volatility_multiplier.py` / `project3/05_intraday_range_prediction`) if you can
  map its output to the same target. Beating your own earlier model is the best story in the project.

## 5. Models and validation

1. Multinomial logistic regression (interpretable, standardised features), then `HistGradientBoostingClassifier`.
2. **Walk-forward by year:** train on all years before Y, test on Y, for Y = 2021 ... 2024. Do not touch the last year until
   the very end (holdout: run it once).
3. Metrics: multi-class log loss and Brier score vs the baselines (main), accuracy on `calm` and `explosive` (the useful
   ends), confusion matrix, calibration plot (predicted vs observed frequency per class).
4. **Ablation:** B1 → B1 + A → B1 + A + C. The gain of each step is the finding.
5. **Null:** shuffle one feature group across days (20 runs) and refit. The real gain must be outside that distribution.
6. **Stability:** the gain per test year, not only the average.

Expected numbers from the research repo, as a sanity check: log-range R² ~0.18-0.23 with B, ~0.25-0.29 with A + B; C adds ~0.
Top features: sigma, FOMC, VIX, gap size, VIX9D / VIX, PD efficiency.

## 6. Session plan (45-90 min each, notebooks in this folder)

| Session | Notebook | Goal | Done when |
|---|---|---|---|
| 1 | `04_data_days.ipynb` | load NQ minute data, build one row per RTH day (open, minute arrays), ET time zone, drop early closes | days table with checked counts per year |
| 2 | `05_target.ipynb` | noise-band sigma(t), rest-of-day range, rolling-third labels without look-ahead | label shares ~1/3 per year; a plot of the target over time |
| 3 | `06_features_context.ipynb` | group A (PD, overnight, gap, VIX, macro flags) | no NaN explosions, every feature known before 09:30 |
| 4 | `07_features_window.ipynb` | groups B and C for W = 30 and 60 | feature table saved to parquet |
| 5 | `08_baselines.ipynb` | B0 / B1 (/ B2) walk-forward, log loss + Brier | baseline table per year |
| 6 | `09_logit_walkforward.ipynb` | multinomial logit, ablation B1 → +A → +C | ablation table per year |
| 7 | `10_gbm_ablation.ipynb` | gradient boosting, same ablation, permutation importance | top features listed |
| 8 | `11_null_stability.ipynb` | feature-group shuffle null, per-year stability | null distribution plot, real gain marked |
| 9 | `12_calibration_use.ipynb` | calibration plots; what to do per class (size, stop width, breakout vs mean-reversion days) | one-page rule table |
| 10 | `13_holdout_writeup.md` | run the holdout once, write the findings (including the negative ones) | README of the project |

## 7. Traps to avoid

- **Look-ahead:** rolling quantiles must be shifted by one day. VIX is the previous close. The window features stop at the
  decision minute.
- **Mechanical targets:** anything measured on the full day (range, close position, "extreme already in") contains the window.
- **Pooling NQ / SP / DJ:** they move together on the same day, so the samples are not independent. Stay on NQ, or cluster by day.
- **Early-close days, DST, missing minutes:** check the counts per year in session 1.
- **Tuning on the test years:** pick the hyperparameters on the training years only. Keep them simple (depth 3, 200 trees).
- **Direction targets:** they are coin flips with these features (section 1). Only add them as a control.

## 8. What the finished project shows

- A real, validated finding: rest-of-day volatility is predictable at 10:00, and you know which context drives it.
- An honest negative result: the shape of the open adds nothing beyond volatility and context (or, if you find otherwise
  on your data, a measured exception).
- The DS toolchain done properly: target without look-ahead, baselines, walk-forward, ablation, permutation null,
  calibration. This is what separates the project from a description of a coin flip.
