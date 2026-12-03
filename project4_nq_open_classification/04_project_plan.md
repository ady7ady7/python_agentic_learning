# Project 4 plan - classify the rest of the NQ session as calm / normal / explosive

Written 2026-12-03. Based on the external brief (same date) and adapted to the data we actually
have. Replaces the direction hypotheses H1-H5 as the main target; they live on as features.

## Goal

At the decision time (end of the opening window), classify the rest of the NQ RTH session as
**calm / normal / explosive**, and show out of sample that the classifier beats simple baselines.
Direction of the day is only a control (prior work: AUC ~0.50, coin flip).

## Data

- **NQ M1**, Dukascopy CFD: `usatechidxusd_m1_2015-12-18_to_2026-12-18.csv` (repo root, gitignored).
  Timestamps are UTC (checked: the open spike sits at 14:30 UTC in winter and 13:30 UTC in summer).
  First bar 2015-12-18, last bar 2026-11-12. Full RTH day = 390 one-minute bars, early close = ~210.
- **VIX, VIX9D** daily history from Cboe (personal, non-commercial use, never redistributed,
  data files stay out of git).
- **FOMC (later CPI / NFP) dates**: a hand-built list.
- The old M5 file (2020-2026) is no longer used.

## Split (frozen)

- **2016-2024**: exploration + walk-forward.
- **2025-2026**: holdout. Not touched until the very end, run once.
- Warm-up: sigma needs 14 days and the label quantiles need 250 days, so the first labels are in
  early 2017. Walk-forward test years: **2018-2024** (train on all years before, test on one year).

## Key definitions

- **Day** = RTH 09:30-15:59 ET. Days that fail the data-quality rules are dropped, with a reason.
- **Window W** = 60 min (decision at 10:30). W = 30 only as a final variant.
- **sigma(t)** = mean over the previous 14 days of |close(t) / open - 1| at minute t (noise band).
- **Target** = log of (max high - min low from window close to 15:59) / open / sigma(15:59).
- **Label** = tercile of the target vs the previous 250 days (rolling, shifted by one day): calm / normal / explosive.

## Feature groups

- **B. Window volatility** (baseline): window range / sigma, realized vol of M1 returns, ratio to its 20-day mean.
- **A. Context** (known before 09:30): gap / ATR14, open vs prior-day range, overnight range,
  prior-day efficiency, ATR14 percentile over 30 sessions ("calm period", from H1 v2), VIX prev close,
  VIX percentile, VIX9D / VIX, FOMC flag, weekday.
- **C. Shape of the open** (from H2 / H5 / the boolean ideas): PDH / PDL / PDC touched, OR5 breaks,
  retest of the open, open crosses, efficiency. Expected ~0 on top of A + B. Measuring that is a result in itself.

## Validation

Baselines B0 (class frequencies), B1 (group B only), B2 (own XAUUSD range-model idea if mappable).
Multinomial logistic regression, then gradient boosting. Ablation B1 -> +A -> +C. Metrics: log loss,
Brier score, accuracy on calm / explosive, confusion matrix, calibration. Permutation null per
feature group. Gain reported per test year.

## Files

| File | Content |
|---|---|
| `build_data.py` | DE: raw CSV -> bronze Parquet -> silver (all bars with session trade_date, session label, day_status + days table with reasons), reconciliation; later VIX + FOMC. Gold (one row per day, model filter valid days) built from silver. |
| `01_target_features.ipynb` | sigma(t), target, labels without look-ahead, feature groups A / B / C |
| `02_models.ipynb` | baselines, logit, GBM, ablation, null, per-year stability |
| `03_results.ipynb` + README | calibration, rules per class, holdout run once, findings (negative ones included) |

## Traps

Look-ahead (shift rolling quantiles, VIX = previous close, window features stop at the decision
minute); mechanical targets (anything on the full day contains the window); tuning on test years;
early closes, DST and missing minutes (checked in `build_data.py`).
