# Session Archive

<!-- One entry per session, newest on top. Appended automatically at end of each session. -->
<!-- Format: date | score | difficulty | 5–10 lines max per entry -->

---
## 2026-12-18 | Week 17 Day 5 | Score: 60% | Difficulty: 5/10 | ~1h
**Covered:** first session-level table from October in one `agg` (user_id, n_events, n_views,
n_carts, has_purchase, n_products, start/end) + duration via `unix_timestamp`; written to
`data/gold/sessions_oct`. All checks match (9 244 421 rows, has_purchase 0.0681, n_views 4.41,
mean duration 1 042 s, median 63 s). Purchase rate per `views_capped` with `F.least`: 1 view
0.031 -> 2 views 0.088, flat ~0.085-0.095 after; noted the ~2.8x jump.
**Problems / gaps:** Spark code fully correct; deliverables missing - warm-up W1/W2, read-back
(checks ran on the in-memory df), mean vs median comment, seaborn chart, 0-view and causation
comments. Checks done as 5 separate selects instead of one.
**Reinforce next:** Monday warm-up = finish the chart + 3 missing comments; weekly quiz W17.
Spark syntax "no longer wild" - patterns sticking.

---
## 2026-12-17 | Week 17 Day 4 | Score: 93% (Block 0 only, 28/30) | Difficulty: 4/10 | ~20 min
**Covered:** 5 drills on October, all matching check values: distinct buyers (347 118), avg price
per event type, top purchase categories (filter first), sessions per user (bot-like user with
7 400 sessions), electronics vs rest conversion from sums (0.0281 vs 0.0117, null group 0.0131).
**Problems / gaps:** `.desc()` attached to the DataFrame instead of the column; row-level division
inside `agg` (MISSING_AGGREGATION) - fixed to `F.sum / F.sum`. D4 comment (bot? silver?) missing.
**Reinforce next:** Blocks 1-2 (sessions table, views_capped chart) moved to W17D5.
Felt more confident with the patterns.

---
## 2026-12-16 | Week 17 Day 3 | Score: 90% | Difficulty: 4-5/10 | ~10 min (mini session)
**Covered:** toy table drills on yesterday's misses: distinct users per brand without vs with a
purchase filter first (2/3 vs 1/1); share of sessions with a purchase via per-session max flag
then avg (0.5), explained vs the per-event average.
**Problems / gaps:** per-event version (step 1 of drill 2) not run, only described; "number of
sessions" should be "share of sessions".
**Reinforce next:** keep high-volume Spark drills; per-event vs per-session grain on real data.

---
## 2026-12-15 | Week 17 Day 2 | Score: 77% | Difficulty: 6/10 | ~2h+
**Covered:** gold table fixed (purchases / views, 168 rows re-saved). 13 Spark drills on October
bronze with check values: one number via select + first()['x'], filter + avg, groupBy count,
count_distinct per group, to_date per day, events per session (4.59), revenue per brand, price
buckets with chained F.when. Own approach: 0/1 event columns via F.when(...).otherwise(0), then
F.sum - and ratios of sums inside agg, both valid. Proportions test redone with definition,
trading analogy and an input table: toy, strategies C vs D (p = 0.21), apple vs samsung
(3.79% vs 3.60%, p ~ 1e-49, +5.3% relative).
**Problems / gaps:** B3 did not filter purchases first (counted all users, not buyers) - noticed
the mismatch but didn't fix; C3 averaged the per-event purchase flag (0.0175) instead of a
per-session flag (0.068); D2a and the a-vs-b comment missing; by_hour fix not visible. p read as
"21% it's luck" - p is how often luck alone would give a gap this big if rates were equal; pp
difference and weekend comparison missing in 2c. D2b: his 0.0067 is correct (zero-purchase
brands count as 0); my check 0.0116 dropped them via F.when null - my error.
**Reinforce next:** filter before group (B3), grain of a flag - per event vs per session (C3);
more drills, fewer new things; p-value wording.

---
## 2026-12-14 | Week 17 Day 1 | Score: 64% | Difficulty: n/a | -
**Covered:** warm-up on a toy DataFrame: recipe -> select -> first() -> Row['total']; F.when
without otherwise gives null, avg skips nulls (1.0 vs 0.75). First gold table: bronze ->
groupBy(dayofweek, hour) -> views/purchases -> toPandas (168 rows). Seaborn heatmap weekday x
hour + line chart by hour. Proportions z-test weekend vs weekday (after corrections): weekend
1.80% vs weekday 1.49%, p ~ 0, +0.31 pp, +21% relative. Scored on blocks 0-2 (32/50).
**Problems / gaps:** conversion inverted (views / purchases) for the 3rd session; gold CSV still
holds the per-brand table; by_hour summed the conversion column (quiz Q8 again); weekend as
dow >= 5 (Thu-Sat) instead of isin([1, 7]); ztest fed row counts instead of purchase / view sums.
The test was introduced without explaining its inputs - my fault; redo tomorrow.
**Reinforce next:** fix gold conversion + by_hour first; proportions test again with a proper
definition, trading analogy and different data; high-volume Spark aggregation drills (he asked
explicitly for many more small exercises to make the patterns automatic).

---
## 2026-12-11 | Week 16 Day 5 | Score: 58% | Difficulty: n/a | light Friday
**Covered:** weekly quiz W16 23/40 (Spark recipes vs actions, agg -> withColumn, session flags,
max vs sum over F.when, partitions + dynamic overwrite, idempotency, read-back checks, average of
rates vs overall rate). README questions annotated 12/20 - good ideas (LTV, seasonality,
clustering of users), churn meanings described.
**Problems / gaps:** Q1 recipe vs result 0/5 (2nd time this week); F.when without otherwise gives
null, not 0; partitions/dynamic overwrite "don't know"; idempotency confused with incremental
load. README: 205 still in Q1 (should be 54.9), columns vague, churn meaning not picked, Q4
seasonality not answerable with Oct-Nov only.
**Reinforce next:** recipe -> select -> action; F.when null; dynamic overwrite; idempotency
definition; back to seaborn + stats on a small gold table.

---
## 2026-12-10 | Week 16 Day 4 | Score: 81% | Difficulty: 7/10 | ~1h30
**Covered:** bronze layer finished: bronze.py moved to src/, month 'yyyy-MM', limit removed,
write_bronze partitioned by month, check() reading back from disk, __main__ with sys.argv. Runs
Oct, Nov, Oct from the terminal: Oct 42,448,764 rows (= CSV), Nov 67,501,979, Oct rerun kept 43
files and the same count, Nov untouched - idempotent. Parquet 1.4 GB vs 5.3 GB CSV (Oct).
Warm-up: nulls per column via comprehension in select + dict comprehension filter (category_code
13.5M, brand 6.1M, user_session 2); views/purchases per brand with F.sum(F.when). Scored on
blocks 0-2 (65/80); block 3 (funnel conclusion, README) not reached - session over-scoped.
**Problems / gaps:** conversion inverted (views / purchases = 205 is views per purchase, and an
unweighted mean over brands; shop-wide is 54.9 views per purchase) - the 205 went into the README;
assert 3 (month == argument) missing; size comment missing; Column recipes called like functions
(`per_brand(F.avg(...))`); referencing columns inside agg before they exist. Focus issues lately.
**Reinforce next:** Spark agg -> withColumn order; recipe + select + action; back to seaborn /
stats / ML on aggregated Spark output (toPandas) so they are not forgotten.

---
## 2026-12-09 | Week 16 Day 3 | Score: 72% | Difficulty: 8 -> 6-7/10 | ~1h
**Covered:** separate distinct counts with a comprehension in one select (3.02M users, 9.24M
sessions, 3.06 sessions per user). Cart puzzle in Spark: 30,220 duplicate rows (0.07%), 337,699 of
629,560 buying sessions (54%) have no cart event, carts/purchases per day jumps (0.86 -> 1.62).
Session flags via F.max(F.when(...)), daily counts via F.sum(F.when(...)). Toy partitionBy +
dynamic overwrite works. bronze.py started: get_spark, read_raw, to_bronze (timestamp parse,
month, ingested_at) tested on 5 rows. Fixed Windows "Python worker failed to connect back"
(PYSPARK_PYTHON = sys.executable, restart kernel). Session was over-scoped - asserts, idempotency
runs and README moved to next session. Scored on 65 pts in scope (47/65).
**Problems / gaps:** hypotheses not written before the code (used the scaffold's ideas), no
final conclusion on the funnel; month format 'M-y' gives '10-2019' instead of '2019-10' (not
sortable, breaks the month == argument check); limit(5) left inside to_bronze; bronze.py sits in
the project root, not src/; `bronze = bronze.to_bronze(raw)` shadows the module.
**Reinforce next:** F.select + action vs Column recipes; finish bronze.py (write, 3 asserts,
Oct/Nov/Oct rerun), funnel conclusion from the cart puzzle, README questions.

---
## 2026-12-08 | Week 16 Day 2 | Score: 74% | Difficulty: 6/10 | ~2h
**Covered:** project 4 (NQ) paused - direction change to project 5: e-commerce clickstream (Kaggle
REES46, Oct + Nov 2019), PySpark + Airflow, real ML later. PySpark 4.3.0 set up (Hadoop 3.5.0,
winutils 3.4.0 in C:\hadoop for Parquet writes on Windows). Explicit StructType (category_id as
long), lazy evaluation. pandas vs Spark on Nov (9 GB): pandas full read 1m18s / 10.5 GB RAM,
usecols 40s / 2.9 GB, Spark read + groupBy(day, type) 12.5s. October: 40.8M views, 927k carts,
743k purchases, 55 views per purchase (~1.8%), nulls category_code 32% / brand 14%. README with
5 business questions. Spark syntax partly looked up online / with an LLM (new tool).
**Problems / gaps:** count_distinct(user_id, user_session) counts combinations, not users and
sessions separately; no pandas aggregation / equality check vs Spark, no written answers in
block 4; README questions lack the columns needed and the "can this data answer it" check
("churn" is ambiguous: drop-off inside a session vs a customer not coming back).
**Reinforce next:** separate distinct counts; carts < purchases ratio looks suspicious (missing
cart events?) - first data-quality question for silver; sessions and funnel in Spark.

---
## 2026-12-07 | Week 16 Day 1 | Score: 72% (36/50, block 3 moved to W16D2) | Difficulty: n/a
**Covered:** warm-up (dict comprehension over a config dict with inclusive minute count, named agg,
filtered agg) 10/10. build_data.py: session default 'overnight', `day_status` renamed and
`fillna('no_rth')` assigned, constants in `__main__` removed, asserts for labelled bars and for
valid days (full RTH + 09:30 bar, filtered to valid first), crosstab year x status, INSTRUMENT
config dict with US / DAX settings in a comment block, file names from the instrument name.
**Problems / gaps:** INSTRUMENT dict defined but not used - 570/959/960/1079, +6h, the time
zone, 390, '09:30'/'15:59' and RAW_PATH still hardcoded, so switching to DAX would only rename
files; old `valid_days_per_year` (counts all statuses) still printed; `~x.any()` on a single
value (use `not`); `iloc` with a boolean mask (works only on a 0..n index, use `bars[mask]`).
**Reinforce next:** wire the config dict into every function; gold step 1 (window vs rest range)
first thing in W16D2, then sigma(t).

---
## 2026-12-04 | Week 15 Day 5 | Score: 76% (45/60 + quiz 31/40) | Difficulty: n/a
**Covered:** warm-up (dict comprehension via `.items()`, named agg, transform share) 10/10.
build_data.py final: session_date (+6h), session labels from minutes since midnight, days table
with FULL_DAY_BARS constant, silver = all bars + day status via merge `validate='m:1'`, asserts
instead of prints, independent reconciliation - the RTH count check caught the swapped
`hour + 60*minute` formula on the first run. Script run twice. Blocks 1-2: 45/60.
**Problems / gaps:** inverted asserts at first (assert describes the good state, not the bug);
1.52M bars 00:00-09:29 left with session None (default=None instead of 'overnight'), no
"every bar labelled" check; `fillna('no_rth')` not assigned (4 sessions: 2018-12-05, 2021-04-02,
2023-04-07, 2025-01-09); valid days per year still counts all statuses; constants redefined in
`__main__`. Confusion between per-bar `session` and per-day `day_status`.
**Reinforce next:** quiz W15 done 31/40 (weak: localize vs convert, reconciliation definition, PDH/PDL after early close); the 4 fixes above; then gold / target in
01_target_features.ipynb.

---
## 2026-12-03 | Week 15 Day 4 | Score: 70% | Difficulty: 5/10 | ~2h (over-scoped again)
**Covered:** (score raised 65 -> 70 for the silver design call) project 4 re-scoped from an external brief: classify rest-of-session volatility
(calm / normal / explosive) at 10:30, not direction; plan in project4/04_project_plan.md, NQ M1
2016-2026, split 2016-2024 / holdout 2025-2026. DE: bronze Parquet (224 MB CSV -> 115 MB, types
kept), days table with named agg, has_0930, `np.select` statuses; 2017-07-03 found as worst day.
His design call (correct): silver must not drop non-valid days - keep all bars with session +
day_status, filter for the model only in gold (prior-day features, rolling windows, overnight).
**Problems / gaps:** RTH window ended at 15:00 (331 bars), `np.select` choices swapped vs
conditions, silver saved as daily rows not bars, reconcile asserts compared objects with
themselves, checks via print not assert, valid days per year counted all days. Code in the
notebook, `build_data.py` still a skeleton.
**Reinforce next:** move code into build_data.py with the new silver design (all sessions,
session trade_date from 18:00); independent counts in reconciliation; quiz W15.

---
## 2026-12-02 | Week 15 Day 3 | Score: 70% | Difficulty: 5/10 | ~2h (session over-scoped)
**Covered:** done solo, docs only. Warm-up: transform version + timing, frozen default argument
fixed with `None` pattern. NQ data: UTC -> ET with tz_localize/tz_convert, vault split changed to
2020-2024 explore / 2025-2026 test (frozen from now), 267 bars/day explained (16:15-17:55 break).
Hypotheses v2: H2 expanded into features (midpoint, both extremes, breakout with 1h cooldown),
H5 mechanism (thin overnight book), new H6/H7: noise band x open inside/outside prior range.
Decisions: ATR14; calm = ATR14 below 25th pct of last 30 sessions (realized vol, no IV yet).
**Problems / gaps:** RTH filter `minute >= 30` applied to every hour (~34 bars instead of 78);
bar counts done on full day, not RTH; Friday low count is no evening session, not holidays;
`%%timeit` UnboundLocalError (cell runs as a function, `df = df.merge` makes df local);
equality check via `.values.all()`. H1/H5 tables, outcomes and base rates not written.
**Reinforce next:** RTH filter + valid-day rules as DQ checks (78 / 42 bars, 2022-03-16 anomaly);
H1/H5 tables with one value per decision.

---
## 2026-12-01 | Week 15 Day 2 | Score: 62% | Difficulty: 5/10 | ~2h
**Covered:** quiz W14 (39/80). Warm-up: `groupby().transform()` concept, version B (agg + merge
back) of bar range / daily mean range; merge trap - merging a whole duplicated day multiplied
rows (366k -> 435k), `validate='m:1'` raised MergeError; transform can't multiply rows. Research
brief with sources (project4/01_research_brief.md); long open-ended response in 02_hypotheses_v2.md:
H1 reframed as "discovery open after low recent vol -> vol/trend expansion", multi-day range trap,
long/short split, boolean-feature idea, question on what replaces arbitraged effects.
**Problems / gaps:** quiz: mutable default `end=dt.date.today()` (0/10), `runs/` without colon,
log_model name vs register_model, Q4 margin without the noise argument. Warm-up versions A
(loop) and C (transform), timings and equality check not done. Task 3b (H1/H2/H5 in measurable
form: condition / outcome / base rate) not done - needed before any data exploration.
**Reinforce next:** 3b measurable hypotheses first; default-argument trap; transform timing vs loop.

---
## 2026-11-30 | Week 15 Day 1 | Score: 65% | Difficulty: 5/10 | ~45 min (light start)
**Covered:** new direction after a career-doubt talk: MLflow paused as a topic (returns inside the
project), focus on pandas volume + vectorization, stats, ML classification, DE practices. New
project: NQ US session open, classify the rest of the session from context known by 9:45.
Warm-up slow vs fast: loop ~6 s, apply 0.8 s, vectorized 0.8 ms. Leveling quiz (pandas/stats/DE).
Raw brainstorm: 6 hypotheses (discovery open + low vol, test of nearer prior-day extreme,
first-hour range MR, overnight-extreme sweeps, gap fade) - saved in project4 folder.
**Problems / gaps:** read 814 us vs 801 ms as "not a big difference" (1000x); `%timeit` inside the
loop instead of `%%timeit` on the cell. `transform` usage, merge with duplicate keys (rows
multiply), chained assignment, p-value definition, OLTP vs OLAP, idempotent vs incremental.
**Reinforce next:** research brief vs his hypotheses; transform + merge validate in warm-ups;
weekly quiz W14 still to do.

---
## 2026-11-27 | ML Phase - Week 14 Day 5 | Score: 75% | Difficulty: 5/10 | ~1h
**Covered:** decision: training data stays on the Dukascopy CSV, live runs on Twelve Data - treated
as an out-of-sample experiment, noted in a docstring in retrain.py. `__main__` wired end to end:
champion by alias + challenger, both on fair rows -> `should_promote` -> run logged -> registered
(v3) + `challenger` alias -> `champion` moves only on True. Real run: False, champion stayed on v2.
True branch tested with margin=-1 (v4 got both aliases), then rolled back: champion -> v2,
checked in the UI. Warm-up: string 'True'/'False' compared as strings, groupby mean.
**Problems / gaps:** `log_model` folder name didn't match `runs:/.../model` (fixed after the error);
no `MARGIN` constant, decision not logged in params, no single summary print; `set_tracking_uri`
still after `load_model`; 1a/1b and 2b (coef check) skipped; docstring placed after the imports -
not a module docstring; warm-up W1 kept the mae as strings.
**Reinforce next:** weekend quiz W14; next week - clean up retrain.py `__main__` into a function,
decision into the run, then the next track (export champion to the deploy repo / live error check).

---
## 2026-11-26 | ML Phase - Week 14 Day 4 | Score: 70% | Difficulty: 6/10 | ~1h30
**Covered:** `get_history(symbol, start, end)` in live_data.py - 14-day chunks with
`pd.date_range` + `union([end])`, loop over pairs with `zip(dates[:-1], dates[1:])`, error checks,
sleep for the rate limit, concat, dedupe, sort, floats. Overlap check Twelve Data vs CSV on
07-15..07-17: merged on time, OHLC differences described, power in 8:15-9:00 per day compared.
Warm-up: DataFrame iteration trap predicted correctly, `set_index` + filter + `.items()` / `.to_dict()`.
**Problems / gaps:** `.dt.date` (object) compared with Timestamp - fixed with `.dt.normalize()`.
2c only half done: power per bar as (close-open)/open instead of `close.pct_change()` (the model's
definition), and only the 8:15-9:00 window - not the target ratio. "Differences not big" without a
yardstick: 0.0082 vs 0.0103 is ~0.2 in log terms vs model MAE 0.30. Abs diff hides the TD bias.
`end=dt.date.today()` as default is evaluated once at import. concat inside the loop instead of a list.
Full fetch (1d) and Task 3 not done - moved to tomorrow, done methodically with guiding questions.
**Reinforce next:** compare a difference against a yardstick (model error); data merge checklist
(coverage, hours, duplicates, schema, overlap) before concat.

---
## 2026-11-25 | ML Phase - Week 14 Day 3 | Score: 85% | Difficulty: 5/10 | ~1h
**Covered:** champion restored from production run d068c9f0 in a notebook cell: `register_model`
-> v2, `champion` alias on it, `load_model()` works again. Registry now: v1 challenger, v2 champion.
Leftover w14d2 / failed runs deleted in the UI. `should_promote()` in retrain.py: raises ValueError
when the rows differ, promotes only if MAE better by more than margin (0.02) and R2 not worse -
False on the real numbers, True / raise on made-up dicts. Warm-up: named agg + share via mean.
**Problems / gaps:** warm-up W3 iterated the DataFrame again (column names) - needed the hint;
`|` / `&` on plain bools instead of `or` / `and`; no `set_tracking_uri` before load in `__main__`.
**Reinforce next:** Friday - wire `should_promote` to register/alias in retrain.py; DataFrame
iteration trap one more time in the warm-up.

---
## 2026-11-24 | ML Phase - Week 14 Day 2 | Score: 70% | Difficulty: 7/10 | ~1h
**Covered:** challenger logged again from scratch in retrain.py: tracking URI before experiment,
features as one string, fair dates as params, metrics taken from the score dicts (nothing typed by
hand), `log_model(name='model')`. First `register_model` + `challenger` alias from the script.
Old w14d1 runs deleted in the UI. Warm-up: groupby sum, dict comprehension over `.items()`, named agg.
**Problems / gaps:** `runs/` without the colon registered 4 versions pointing at nothing; alias call
got the ModelVersion object instead of the name; dates first put into metrics. While cleaning the
UI the whole registered model was deleted, champion included - `@champion` no longer exists, the
local predict script cannot load. Warm-up W3: count of wins, not the share (`mean`). 3c/3d unanswered.
**Reinforce next:** restore the champion from run d068c9f0 (register + alias = repetition); clean up
leftover w14d2 / failed runs; still needs the map open - more repetition before the promotion rule.

---
## 2026-11-23 | ML Phase - Week 14 Day 1 | Score: 65% | Difficulty: 8/10 | ~1h
**Covered:** `fair_rows(test, cutoff)` + `CHAMPION_TRAIN_END` in retrain.py; both models on the same
281 fair rows: champion 0.30196 vs challenger 0.30163. First run logged from code
(`start_run` + `log_params` / `log_metrics` / `log_model`) into xauusd_volatility_windows, found
and compared with the production run in the UI. Warm-up: groupby Series + `.items()`, named agg.
**Problems / gaps:** expected `log_model(name='xauusd_range_multiplier')` to create version 2 -
`name` is only the artifact folder inside the run; registering is a separate call. Metrics
hardcoded (0.3016) instead of taken from the fair `score()` dict; dates logged from the 285-row
test, not the fair rows; features as a list, not a string; `set_experiment` before
`set_tracking_uri`. Script run 3 times = 3 runs. Iterating a DataFrame gives column names.
**Reinforce next:** run vs logged model vs registered model - which call writes where; repeat the
logging from scratch, then `register_model` as the only new step.

---
## 2026-11-20 | ML Phase - Week 13 Day 5 | Score: 72% | Difficulty: 3-4/10 | ~45 min
**Covered:** MLflow step 1 by clicking in the UI only - experiments, the production run, the
registered model `xauusd_range_multiplier` v1 with `champion`, linked back to its source run
(same test_mae 0.30196). Saw that deleting a registered model leaves its runs in place. `fair_test`
(test rows from 2025-06-17) built in retrain.py, champion scored on it: 0.30196 on 281 rows.
Warm-up: dicts from two lists, close-open, up days only - correct values.
**Problems / gaps:** challenger not scored on `fair_test`, so no side-by-side comparison; 1a count
was 5 instead of 4 (`<=` vs `<`) and not done in code. Promotion rule written
without an explicit margin vs the 0.023 noise (he had it in mind). Warm-up without
type comments; W3 recomputed W2 instead of filtering it, and overwrote `days_ranges`.
**Reinforce next:** promotion rule = beat the champion by more than the noise; keep exploring MLflow
in the UI after each new step (he likes it); next slice - log the challenger as a run.
**Weekend quiz W13:** 57/70 (~81%, ~20 min). Strong: rollback by alias, run vs version, split/score
reuse, string sum. Gaps: Q1 missing log -> register -> alias steps (and editing the predict file is
the thing aliases avoid); Q5 called it leakage - the real problem is different rows = different
difficulty, not comparable.

---
## 2026-11-19 | ML Phase - Week 13 Day 4 | Score: 70% | Difficulty: 8/10 (MLflow part) | ~1h15
**Covered:** retrain.py refactored into `split_table`, `score` (any fitted model, any rows) and
`train_and_evaluate` built from them; challenger numbers unchanged (MAE 0.30033). Champion loaded
by alias and scored on the same 285 test rows: champion 0.30069 vs challenger 0.30033. Warm-up:
two dicts with the same keys combined into a third (comprehension, no loops) - worked.
**Problems / gaps:** MLflow logging + registering + alias in one task was overwhelming - run vs
experiment vs registered model not clear yet. 2c/2d (rows the champion trained on), Task 3 and
Task 4 not done. Warm-up rounding/sign details.
**Reinforce next:** MLflow from zero in small slices with the UI; 2c/2d fair-rows filter.

---
## 2026-11-18 | ML Phase - Week 13 Day 3 | Score: 65% | Difficulty: 5/10 | ~1h30
**Covered:** retrain.py - notebook feature pipeline moved into `build_training_table()` and
`train_and_evaluate()` (chronological 80/20, baseline MAE, test period dates), runnable from the
terminal. Full copy reproduced production exactly (1404 rows, MAE 0.30196); after cutting unused
features the table keeps 22 more days (har_w/har_m NaNs no longer drop rows) -> test from
2025-06-11, MAE 0.30033, R2 0.630. Final cleanup (unused columns, macro_path, vectorized
is_thursday, dropna on FEATURES + TARGET only) done by me on request.
**Problems / gaps:** First pass copied the whole notebook cell, no dependency trace; second pass
not run before "should be ok" (KeyError). `macro_path` param ignored, is_thursday still apply.
Warm-up: loop + min/max on strings again (4th session).
**Reinforce next:** run the script before calling it done; same test rows for champion vs
challenger.

---
## 2026-11-17 | ML Phase - Week 13 Day 2 (short) | Score: 60% | Difficulty: 7/10 | ~45 min
**Covered:** Alias mechanics on a toy registered model - promote (move `champion` to a newer
version) and rollback (move it back), production function unchanged while its output changed
(19.91 -> 32.89 -> 19.91 -> 149.91). Fixed the test_mae tag and description on
`xauusd_range_multiplier` v1 (0.3019).
**Problems / gaps:** Felt overloaded - second day of new MLflow API in a row; Task 2 reused
the worked example instead of the 2b-2d twist, 2e answers missing. Tag value still typed by hand
after reading it. Warm-up: W1 comprehension right (no loop), W2 filter reversed (> instead of <),
no expected-type comments.
**Reinforce next:** consolidate - no new MLflow calls tomorrow beyond log/register; alias = label
on one version, code always loads @champion.

---
## 2026-11-16 | ML Phase - Week 13 Day 1 | Score: 75% | Difficulty: 6/10 | ~1h
**Covered:** MLflow Model Registry - run d068c9f0 registered as version 1 of
`xauusd_range_multiplier`, alias `champion`, description + test_mae tag. Production loader now
uses `models:/xauusd_range_multiplier@champion` instead of a hardcoded run ID; old and alias
loads give an identical prediction (36.8507).
**Problems / gaps:** Task 3a - thought swapping models means changing the alias in code; the
point is the code never changes, you move the label (rollback = move it back). test_mae tag
typed by hand as 0.32 (real 0.302) - exactly why it should be read from the run. Warm-up W3
computed max-min price instead of size * price; no expected-type comments; W1 loop again.
**Reinforce next:** alias = movable pointer, code stays fixed; read metrics programmatically.

---
## 2026-11-13 | ML Phase - Week 12 Day 5 | Score: 72% | Difficulty: 5-6/10 | ~1h30
**Covered:** Retry with backoff wired into live_data.get_recent_bars (get_with_retry, permanent
errors returned at once, 429/5xx retried 2/4/8 s); wrong-key test returned HTTP 401 instantly.
Week 11 + Week 12 quizzes (88/130 = 68%): retry classification 10/10, shift(1) leakage fix,
feature_names_in_ ordering, hour-gated macro flags.
**Problems / gaps:** Warm-up: W1 loop instead of comprehension + max() on strings; W3
groupby-sum on string sizes concatenated ('251' instead of 8) and went unnoticed - string types
from APIs, 3rd session in a row. Quiz: A3 picked the overfit model (test MAE decides), B2 missed
same-rows comparison after dropna, Q4 missed column selection as the main BigQuery cost cut,
Q6 named one clock-bug effect instead of two.
**Reinforce next:** check dtypes before aggregating; ship by test/CV error; compare models only
on identical rows; BigQuery cost = columns read.

---
## 2026-11-12 | ML Phase - Week 12 Day 4 (short) | Score: 80% | Difficulty: 3/10 | ~30 min
**Covered:** Warm-up dict comprehensions on API-style string prices (float conversion, bar
range, filtered dict). Gold's intraday volatility profile: M5 resampled to 1h OHLC (named agg),
dropna, mean hourly range by hour - top 3 are 9 ET (13.91), 10 ET (13.81), 8 ET (12.75), i.e.
US data releases + stock market open, which confirms the clock fix. Retry task left for later -
already in place in the deploy project.
**Problems / gaps:** W1 missing `float()` - dict holds strings '4081.20' (same gap as Day 3).
W3 computes the range twice. No interpretation comment for Task 2.
**Reinforce next:** convert API strings at the point of reading; retry in live_data.py (1a-1c).

---
## 2026-11-10 | ML Phase - Week 12 Day 3 (interview prep) | Score: 70% | Difficulty: 6-7/10 | ~1h20
**Covered:** Screening-call prep, Q1 (Python script pulling data from a REST API). Retry with
exponential backoff - temporary (429, 5xx, timeouts) vs permanent (400, 401) failures. Wrote
the STAR answer + 3 follow-ups (API failures, data correctness, scaling). Earlier the same day:
new LinReg ported to the deploy repo, 429 from Render diagnosed, Worker retry added, backend
moved to Google Cloud Run.
**Problems / gaps:** Retry code used `except` with a status-code condition - status codes are
not exceptions, so every response went to the success branch. `load_dotenv()` after
`os.getenv`. 1b/1c skipped. Warm-up: one-dict shape right, but no `float()` on API strings.
**Reinforce next:** `except` = exceptions only, status codes = `if`; check types of JSON values.

---
## 2026-11-09 | ML Phase - Week 12 Day 1 | Score: 75% | Difficulty: 8/10 | ~2h
**Covered:** Garman-Klass + semivariance (RS-/RS+, 7:15-8:15) tested vs FINAL - add nothing
(0.3020 vs 0.3031-0.3046). TimeSeriesSplit CV on FINAL: MAE 0.342 +/- 0.023 across 5 periods.
Ablation: power, Parkinson, NFP, CPI carry it; ATR14 near zero but kept. Final LinReg (8 features)
logged to MLflow (run d068c9f0...), new range constants k_p75 2138.64 / k_p90 3063.55; one-day
check 10.1 pts predicted vs 8.0 real. Extended macro_releases.csv to Dec 2027.
**Problems / gaps:** Session overloaded (2 estimators + CV + MLflow + calibration). Traps: two-hour
mask with `|`, log(0) = -inf (one all-down day 2025-07-15, fixed with clip), iterating a DataFrame
gives column names. Warm-up W1/W2: list of single-key dicts again (4th time).
**Reinforce next:** `{k: v for ...}` vs `[{k: v} for ...]`; `.min() > 0` check before any log.

---
## 2026-11-06 | ML Phase - Week 11 Day 5 | Score: 80% | Difficulty: 5/10 | ~1h30
**Covered:** Fixed the data clock - `xauusd_m5_et.csv` rewritten from fixed UTC-6 to real
America/New_York (old file kept as backup); proof: release-day biggest bar now at 08:30.
Rebuilt the whole pipeline in one cell. On correct data NFP/CPI days ~2x higher ratio,
Thursday ~1.16x. Best: LinReg TOP3 + Parkinson + log_har_d + NFP/CPI/Thursday flags - test
MAE 0.302, R2 0.627, skill 0.491 (RF same data 0.343). HAR w/m dilute har_d's small gain.
LightGBM (default params) overfits: train MAE 0.219 vs test 0.344.
**Problems / gaps:** Skipped ablation (3b) and final 3x2 table (3c). Skipped np.exp in 2a.
Compared vs production in "pp" across different datasets (old vs new clock).
**Reinforce next:** MAE diffs in target units; compare models on the same data only.

---
## 2026-11-05 | ML Phase - Week 11 Day 4 | Score: 75% | Difficulty: 6-7/10 | ~1h30
**Covered:** Literature features vs a fresh TOP3 reference (log power, log ATR, center_of_mass),
benchmark rows built with `{'config': ..., **evaluate(...)}`. Parkinson (high/low) estimator is
the day's winner: linear test MAE 0.3230 -> 0.3080, R2 0.587 -> 0.630, corr with power 0.81 -
complements power, does not replace it. HAR (after fix): har_d small gain (0.3181 -> 0.3132).
Macro flags (NFP/CPI from BLS dates, `macro_releases.csv`) showed no effect - which exposed
that `xauusd_m5_et.csv` clock is fixed UTC-6, not ET (release spike at 07:30 winter / 06:30
summer) -> training windows shifted vs live pipeline.
**Problems / gaps:** HAR first built from the target ratio, and `log_har_*` still not logged.
Read TOP3 vs all-9 MAE backwards. `day_of_week == 4` is Friday. Warm-up: list of dicts again,
stale variable in W2.
**Reinforce next:** dict comprehension reps; lower MAE = better, compute the diff first.

---
## 2026-11-04 | ML Phase - Week 11 Day 3 | Score: 80% | Difficulty: 6/10 | ~1h30
**Covered:** Start of the 3-day model-benchmark arc. Built a shared `evaluate()` harness
(train/test MAE, R2, skill vs mean baseline) - reproduced production RF (test MAE 0.349).
Linear regression on log features beats RF: L3 (9 features, logged power/ATR) test MAE
0.326 vs 0.349, R2 0.577 vs 0.492, train/test MAE gap 0.044 vs 0.109. L1 (log power only)
gets ~44% of RF's skill. Permutation importance + ablation: power and ATR carry the model,
center_of_mass a distant third, the other 5 add nothing (removing none of them helps).
**Problems / gaps:** Read permutation importance as a share - it's an MAE increase
(shuffling power pushes MAE to ~0.67, worse than baseline). Called MAE differences "pp".
Claimed "better than HAR" before HAR features exist. Skipped 2c (benchmark table) and 3c
(top-3 run). Warm-up: dict comprehension built as list of dicts again.
**Reinforce next:** name a metric's unit before interpreting it; dict comprehension reps.

---
## 2026-10-29 | ML Phase - Week 10 Day 4 | Score: 80% | Difficulty: 7/10 | ~1h30
**Covered:** Built the range-translation layer - converts the model's abstract volatility
multiplier into an actual price range in points. Computed empirical percentile calibration
constants (range_to_power_ratio p75/p90) from historical data, since the ratio's
distribution was too wide/skewed for a single fixed multiplier to be honest. Built
`calibrate_range_bounds()` returning typical/wide price bands symmetric around last close
(no direction predicted), wired into `/predict/live`. Tested live: sane bands around real
gold price (~4000-4100), wide correctly nesting typical.
**Problems / gaps:** Real bug - passed the raw multiplier into `calibrate_range_bounds`
instead of `power_obs * multiplier`, producing an order-of-magnitude-wrong range (negative
price result, caught immediately by instinct). Also a tuple/dict indexing slip in
`api.py` (`observation_data[0]` on an already-unpacked dict) and a `for`-loop-context slip
while drafting the calibration function.
**Reinforce next:** write down each intermediate variable's actual unit/scale in a
multi-step numeric pipeline before passing it to the next function - both real bugs this
session came from losing track of "what scale is this value right now."
**Covered:** Closed the automation loop - built `get_live_observation_features() -> dict`
in `live_data.py`, porting all 9 Day 4 feature formulas (ret_1bar, atr14, otf_streak,
atr_trend, efficiency_ratio_10, sjv_10, center_of_mass, wtc_10) to run on live Twelve Data
M5 bars instead of a historical CSV. Added `/predict/live` to `api.py` - first fully
hands-off prediction path in the project, zero manual feature entry. Tested end to end
through `predict_volatility()`, got a real multiplier (4.2x) out.
**Problems / gaps:** Missed sorting bars by `datetime` before computing shift/rolling
features - Twelve Data returns newest-to-oldest, so every "previous bar" was actually a
future bar relative to market time. Silently produced NaNs on rolling(10) features AND
wrong (not just missing) values on atr14/ret_1bar-derived ones. Second occurrence this
week of an unstated live-feed ordering assumption breaking time-dependent features (after
yesterday's forming-candle catch). Two minor datetime/pytz API mistakes early on
(`.replace(tzinfo=...)` not converting; `.date()` called as a constructor), fixed fast.
**Reinforce next:** standing habit - sort immediately after any external/live data fetch,
before computing anything sequential (shift/rolling/diff).

---
## 2026-10-27 | ML Phase - Week 10 Day 2 | Score: ~85% | Difficulty: 5/10 | ~50 min
**Covered:** Live data sourcing via Twelve Data (REST API, `XAU/USD`, `time_series`
endpoint) - data-engineering groundwork for tomorrow's feature-computation pipeline, not
ML/MLOps. `.env`/`python-dotenv` wired up correctly for the API key (never printed, never
committed). Confirmed, after follow-up, that the feed is genuinely not delayed (checked
timestamp vs actual current time directly, not just prices looking plausible). Independent,
sharp catch: index 0 of the returned bars is the CURRENTLY FORMING candle, not a closed
one - any real pipeline needs to check the candle's minute lands on a clean interval
boundary before treating it as finished data, a concrete requirement now named for
tomorrow. Real gap caught and fixed during review: the `try/except Exception` wrapper
didn't actually implement explicit status-code checking - `requests.get()` never raises on
a non-200 status by itself, so a real API error would have silently fallen through to a
confusing `KeyError` instead of a clear message. Fixed with an explicit
`if status_code != 200: raise` plus a second check for Twelve Data's own
`{'status': 'error'}` JSON shape (HTTP 200 with an error payload inside - a provider-
specific quirk worth remembering for future API integrations).
**Real outcome:** a working, callable, properly error-handled live-data function, with
feed staleness verified rather than assumed, and the forming-vs-closed-candle issue
surfaced independently - solid, low-friction groundwork ("trochę zabawy, ale trudu
niewiele") for tomorrow's feature pipeline.
**Reinforce next:** `requests.get()` never raises on its own for non-2xx status - always
check `response.status_code` explicitly; some APIs return HTTP 200 with an error inside
the JSON body, check the provider's documented error shape too.
**Carries forward:** tomorrow's feature-computation pipeline must explicitly filter out
the currently-forming candle before computing any window-based features on live data.

---
## 2026-10-26 | ML Phase - Week 10 Day 1 | Score: ~85% (quiz ~75%) | Difficulty: 6-7/10 | session
**Week 9 weekend quiz (30 min, ~75%):** solid transfer on structural leakage (A1) and
window-design philosophy (B1/B3), strong MLflow/production reasoning (D1/D2, went and
watched an external guide after Friday - showed in answer quality). Two real, repeating
gaps: A2 identified doctor bias but missed Day 1's actual mechanism (same visit, same
person, same observations - reference-point sharing, independent of bias); C1/C2 misread
R² and train/test gap direction - C2 called a HEALTHY gap pattern (train better than test
on both MAE and R²) "contradictory," when it's literally the same non-leak pattern Day
2/3/4 all showed. This is the second time this month R²-vs-target-variance reasoning
needed correcting (first was Day 3 itself) - worth a live-result recap next time this
comes up, not just quiz-context explanation.
**Main session - FastAPI + Streamlit serving layer:** built the full serving stack on top
of Friday's `predict_volatility()` - FastAPI `/predict` endpoint with a `lifespan` context
manager loading the model once at startup (not per-request), a Pydantic `BaseModel` for
request validation, confirmed via auto-generated `/docs`; called it like a real HTTP
client via `requests`; built a Streamlit UI on top, two servers running simultaneously,
producing a correct predicted multiplier end to end. One real misdiagnosis: blamed a 500
error on dict KEY ORDER, which is never possible (JSON/dict lookups are always by name) -
likely an actual key-name mismatch triggering a crash inside the function instead of
Pydantic's normal 422 validation response. Not independently re-verified this session.
**Real outcome:** first fully working serving stack - trained, tracked, packaged, and now
reachable over HTTP with a clickable UI. Closes the serving layer of the production-grade
arc. Good forward-thinking catch: recognized the UI needs raw-data auto-feature-computation
instead of manually-typed features, and correctly identified that a live, non-delayed OHLC
data source is the real prerequisite - deferred to tomorrow as its own starting point
rather than rushing ahead.
**Reinforce next:** JSON/dict lookups are by key NAME, never position - "wrong order" is
never a valid bug explanation; R²/train-test-gap direction reading, recurring.
**Carries forward, Adrian's own plan:** tomorrow starts with sourcing a live, non-delayed
OHLC data feed (broker/data-provider API - new, non-ML topic) before building the
automatic feature-computation pipeline.

---
## 2026-10-23 | ML Phase - Week 9 Day 5 | Score: ~80% | Difficulty: 8/10 | session
**Covered:** First production-grade piece of the project - MLflow experiment tracking
with a SQLite backend (deliberately chosen over the default flat-file backend to mirror a
real company setup). Logged Day 2/3/4's results as 3 runs, then trained and logged a real
model artifact via `mlflow.sklearn.log_model`, hit and resolved an `UntrustedTypesFoundException`
(skops safety check on `sklearn.tree._tree.Tree`, fixed with `skops_trusted_types=[...]`
since the file is self-created and trusted), reloaded the model fresh and confirmed
`loaded_model.predict(...) == model.predict(...)` returns `True` - the core proof a
tracked model is a reproducible artifact, not just a results record. Wrapped it in
`predict_volatility(model, observation_features: dict) -> float` in a new `.py` file -
first real OOP-adjacent territory this project (module-level constants, type hints,
module-vs-function calling), deliberately shaped `dict in, float out` as the interface a
future FastAPI endpoint will need.
**Real friction, both resolved correctly:** initially read the MLflow UI's Traces/
Evaluation tab (a different module, for LLM-call monitoring) instead of Runs, concluding
nothing worked when it actually did; called the imported MODULE as if it were the function
of the same name (modules aren't callable - needed `pvm.predict_volatility(...)` via an
alias); `.to_dict()` on a multi-row DataFrame without `.iloc[0]` first produces a dict of
per-column dicts, not one row's features.
**Real outcome:** first working end-to-end production artifact - trained, tracked,
reloadable, and wrapped in a clean function boundary. A genuinely new kind of session
(infrastructure, not modeling) - difficulty 8/10 reflects a new tool + new UI + new
language concepts arriving together, not weaker work; judged on learning reached by the
end, not smoothness, per Adrian's explicit framing going in.
**Reinforce next:** MLflow UI has separate Runs vs Traces/Evaluation tabs - an empty
Traces tab is expected, not broken; `module.function(...)` never `module(...)`; `.iloc[0]`
before `.to_dict()` for one row's flat dict.
**Carries forward, agreed:** next session wraps `predict_volatility()` in a FastAPI
endpoint (`/predict`, JSON in/out) plus a small Streamlit UI for manual testing - the next
production-grade layer (serving).

---
## 2026-10-22 | ML Phase - Week 9 Day 4 | Score: ~85% | Difficulty: 5-6/10 | ~2h
**Covered:** Shortest window pair yet - first 15 min of overlap (8:00-8:15 ET) predicting
the rest of the overlap hour (8:15-9:00 ET), motivated by a morning research check showing
intraday volatility autocorrelation is high at short lags and decays fast (shorter gap =
stronger expected signal). Required rebuilding the full feature family from scratch on raw
M5 data (xauusd_m5_et.csv has no atr14/otf_streak/etc. columns, unlike the M15 file) since
M15 would have given only 1 bar for a 15-min window - too thin to aggregate. Two real bugs
caught and fixed during review: an operator-precedence bug in the warm-up
(`mask1 & mask2 < 15` parses as `(mask1 & mask2) < 15` since `&` binds tighter than `<`,
silently wrong with no error), and an off-by-one window boundary (`minute > 15` instead of
`>= 15`, silently dropping the 8:15-8:20 bar from both windows). The boundary fix was
re-run and the result improved further, confirming it mattered.
**Final result:** baseline MAE 0.512, tuned RF test MAE 0.351 (margin 0.161), test R² 0.489
- the BEST of the 3-day window-pair arc on both metrics (Day 2: margin 0.114/R² 0.363; Day
3: margin 0.057/R² 0.183). `realized_power_observation` alone carries 80% of feature
importance (up from 65% on Day 3), growing as the gap shrinks.
**Real outcome:** direct empirical confirmation of the morning's research finding - shorter
observation-to-prediction gaps carry a stronger volatility signal, the opposite of Adrian's
initial suspicion going into the day ("may 1h to zbyt odklejona predykcja"). Closes the
3-day window-pair arc with a clear, literature-consistent conclusion.
**Reinforce next:** operator precedence with `&`/`|` vs comparison operators (second time
this project a silent precedence bug has slipped through - always parenthesize each side
separately); clean up superseded print/comment blocks before pasting notebook work into
tasks.md, so stale and fresh results don't sit side by side unlabeled (happened today,
caught via review).
**Carries forward:** is there a noise floor - does an even shorter/different pair keep
improving, or has this arc found its ceiling? Worth a decision next session on one more
replication vs moving on.

---
## 2026-10-21 | ML Phase - Week 9 Day 3 | Score: ~85% | Difficulty: 4-5/10 | ~1.5h
**Covered:** Tighter, more realistic window pair (premarket 7-8 ET -> first hour of
overlap 8-9 ET, gap=0 between two disjoint windows - not a leak, just two different bars)
plus the full non-leaking Week 8 feature family (~9 features: realized_power, atr14,
otf_streak, sjv_10, efficiency_ratio_10, wtc_10, center_of_mass, atr_trend,
regime_duration, day_of_week), all recomputed from the new premarket window via one
`.agg()` call per window (fluency step up from yesterday's one-groupby-per-feature).
Target std (0.65) came in ~2.5x tighter than yesterday's (1.61) - initially misread as "no
difference," corrected: shorter, more similarly-sized windows produce less day-to-day
drift in the ratio.
**Task 3 result:** baseline MAE 0.482, tuned RF train MAE 0.330/R² 0.593, test MAE
0.425/R² 0.183 - beats baseline by ~0.057 MAE, healthy train>test direction. Feature
importances: realized_power_premarket (65.5%) + atr14 (12.9%) carry ~80% of total
importance; the other 7 features contribute almost nothing.
**Real outcome:** second clean, leak-free result, and a direct empirical confirmation that
Week 8's screening conclusion (realized_power + atr14 as the only real-signal features)
holds on a completely different target/window structure. Expanding 2 features to ~10 did
NOT improve the result (smaller margin over baseline than yesterday) - a genuine, useful
negative finding about the feature family's ceiling, correctly recognized as such rather
than as a failure.
**Reinforce next:** when R² drops a lot between setups but MAE barely moves, check whether
the target's own variance shrank first - R² is relative to that variance, don't read it in
isolation.
**Carries forward, Adrian's own idea:** test whether a 1h horizon is "too detached" - try
tighter/different window pairs (first-5-min -> rest of hour, same-session immediate
continuation) as a replication of this exact pipeline. Also worth a literature check on
window/horizon choices actually used in volatility-forecasting research.

---
## 2026-10-20 | ML Phase - Week 9 Day 2 | Score: ~85% | Difficulty: not rated | ~2h
**Covered:** Pre-task, questioned whether binary 0/1 volatility classification was even
right - research confirmed regression on log volatility is the actual standard (GARCH/HAR
benchmarks), landed on log-RATIO (not raw log-level) as target so exp() converts cleanly to
a plain multiplier, no bias-correction needed. Task 1 - built London Open (3-4 ET) and
London-NY Overlap (8-11 ET) windows; two small pandas slips corrected inline (.dt.day vs
.dt.date collision risk, unnecessary/confused .apply(lambda) for hour masks instead of
plain vectorized comparison). Task 2 - real bug: realized_power_london came back negative
on some days (impossible for a sum of absolute values), breaking np.log into NaN. Root
cause: ret_1bar was signed, so summing across a window let positive/negative bars cancel -
self-diagnosed and fixed with .abs() before the groupby-sum. Task 3 - full discipline
checklist: baseline MAE 0.478, tuned RandomForestRegressor train MAE 0.268/R² 0.645, test
MAE 0.364/R² 0.363 - beats baseline by ~0.11 MAE, gap in the expected direction (train >
test, not inverted).
**Real outcome:** first clean, leak-free result this cycle - London-open volatility
genuinely carries some signal for London-NY overlap volatility, closing the loop Friday's
leak discovery opened.
**Reinforce next:** when building a "sum of magnitudes" feature (realized power, realized
vol, any energy-type aggregate), verify the per-bar quantity is non-negative (.abs()) BEFORE
the groupby-sum, not after.
**Carries forward:** tomorrow, replicate the same observation->gap->prediction, log-ratio
regression structure with different window pairs (15min->15min, first hour->rest of
session), swapping only window boundaries.

---
## 2026-10-19 | ML Phase - Week 9 Day 1 | Score: ~85% | Difficulty: 4-5/10 | ~1h
**Covered:** Task 0 - confirmed realized_power/target_volatility_rose correlation (-0.37),
correctly recognized this as a strong relationship despite initially looking "smaller than
expected." Task 1 - removed realized_power/volatility_ratio/relative_rp, re-screened - the
table came back numerically IDENTICAL to Friday's leaked version, a strong signal the
remaining features carry the same problem independently. Task 2 - re-fit with full
discipline, train/test gap (0.56 vs 0.77-0.80) persisted unchanged - correctly flagged as
still wrong rather than accepted.
**Real diagnostic work (Task 3 + discussion):** correctly and firmly rejected the
hypothesis that atr14 must be dropped for being "conceptually about volatility" -
volatility autocorrelation is real and legitimate, banning it would be absurd. This forced
a sharper diagnosis: verified directly that atr14 and realized_power move together IN THE
SAME ROW - both measured at the exact same moment as the target's own reference point
(rp_at_event). The actual mechanism is STRUCTURAL leakage (feature and target's anchor
share a timestamp) not TEMPORAL leakage (future data) - shift(1) alone would not fix this,
since no future data is touched, just a shared anchor point. Correctly rejected a proposed
lag-based fix as insufficient and independently proposed the right general structure: a
clean observation window -> gap -> prediction window, features from the first, target from
the third, no overlap by construction.
**Real outcome:** a deeper, more generally useful lesson than Friday's original leak -
shared raw material is easy to spot; shared TIMING of an otherwise-unrelated feature and a
target's reference point is a much easier mistake to make unknowingly.
**Reinforce next:** temporal leakage (future data, guarded by shift/time-splits) vs.
structural/reference-point leakage (feature and target anchor at the identical moment,
independent of future data) - new, more general pattern, will recur whenever a target is
defined relative to a feature's own value.
**Carries forward, agreed plan:** rebuild the target with the clean 3-window structure.
Also move from arbitrary bar-count windows (10/20 bars) toward windows anchored to real
market structure (session opens, known liquidity periods) for testing volatility
predictability.

---
## 2026-10-18 | ML Phase - Week 8 Weekend Quiz | Score: ~84% | 14 min
**Format:** transfer-question format, same as recent weeks. 8 questions across research-
grounded feature engineering, overfitting discipline, the realized_power leak, and
judgement.
**Strong:** B1/B2 both precise - correctly distinguished what a small train/test gap does
(process quality) vs does not (model usefulness) tell you, and correctly flagged an
inverted gap (test>train) as a leak red flag. C2 correctly named the key mechanism
difference between this week's leak and same_candle_pullback (structural impossibility vs.
shared-raw-material entanglement). D1 gave a clear, well-reasoned pushback against "the
week was wasted."
**Pattern to watch (not new, two instances this quiz):** C1 and C3 answered "in the spirit"
of the question without closing on the precise mechanism asked for (C1: didn't articulate
WHY current-bar X predicts the future-vs-now comparison; C3: didn't name that features
DERIVED from a leaking feature also need removing). A2 and D2 similarly under-engaged the
contrastive half of a two-part question (the 150-feature scaling case; the actual
distinguishing criterion between sound target-pivoting and target-shopping).
**Carries forward:** Monday - fix the realized_power leak (drop it + its two derived
features from the model inputs), re-screen and re-fit on the cleaned set.

---
## Week 8 summary (2026-10-12 to 2026-10-16)
| Day | Focus | Score | Difficulty |
|---|---|---|---|
| Mon | OTF streak feature, iterative function practice | ~90% | 5/10 |
| Tue | research-grounded features, realized_power strongest | ~95% | 5/10 |
| Wed | 7 realized_power-family features | ~90% | 6/10 |
| Thu | RF vs XGBoost, no overfitting, target itself weak | ~90% | 5/10 |
| Fri | volatility target pivot, strong-but-leaky result | ~80% | 5-6/10 |

**Arc:** Opened with dedicated practice on stateful iterative functions (a real gap
self-identified the prior Thursday), applied directly to a new feature (OTF streak, a
Market Profile/Jim Dalton concept). Found `realized_power` as the project's strongest
single feature (Tue), then spent two days building and screening a disciplined family of
13 literature-motivated companion features (Efficiency Ratio, Concentration, SJV, Relative
RP, Center of Mass, Wick-based features) - several with small-but-real individual effects.
Thursday's full RF/XGBoost comparison, run with a complete overfitting-prevention checklist
(bounded grids, TimeSeriesSplit, mandatory train/test gap check), showed ZERO overfitting
but also essentially no improvement over Friday-the-week-before's thin 4-feature baseline -
a genuine, well-earned negative result pointing at the TARGET (direction/continuation) as
the real bottleneck, not feature count or tuning. Friday's pivot to a volatility target
looked dramatically more promising - until the suspiciously large effect sizes and an
inverted train/test AUC gap revealed a real leak (the target and three "features" share
`realized_power` as raw material). Adrian self-flagged the suspicious result himself before
the cause was identified - correctly, if not yet fully diagnosed.
**New skill explicitly built on this week, not just flagged:** stateful/iterative function
writing (OTF, Center of Mass) - practiced directly rather than left as an abstract gap.
**Adrian's stated goals going into Week 9:** fix the realized_power leak and see if a real
effect survives; move toward building genuinely deployable/effective models rather than
open-ended target exploration; flagged (not committed) interest in k-means clustering on
trend features and breakout-validity metalabeling as possible new directions.
**Full technical writeup:** `project4_trend_regime/mean_reversion_findings.md` from Week
6-7 - this week's feature-engineering work is documented in session notes, not yet merged
into that file; worth updating before the project moves further if useful as a reference.

---
## 2026-10-16 | ML Phase - Week 8 Day 5 | Score: ~80% | Difficulty: 5-6/10 | ~1h10
**Covered:** pivoted to a volatility target (`target_vol_rose` - does realized_power rise
20 bars after an event vs. at the event) - better balanced (44.5/55.5 vs. 83.6/13.4).
Univariate screen showed dramatically larger Cohen's d values than any direction-target
screen this project (realized_power d=-0.82, relative_rp d=-0.85, volatility_ratio d=-0.81
vs. a max of ~0.16 for continuation). RF/XGBoost then showed test AUC (0.80/0.77) far ABOVE
train AUC (0.56) - an inverted, highly unusual pattern Adrian correctly flagged as
suspicious ("OR THERE IS A TRAP") without pinning down the mechanism.
**Root cause (not yet fixed, deferred to next week by Adrian's explicit end-of-week call):**
`realized_power` is used simultaneously to DEFINE the target and as a FEATURE fed to the
model; `volatility_ratio`/`relative_rp` are themselves built from `realized_power`, so three
"features" are mathematically entangled with the target's own construction - explains both
the inflated Cohen's d values and the inverted train/test AUC. Same leakage family as
`same_candle_pullback` from the pullback project, different construction pattern (shared
raw material between target and feature, not a structurally-impossible value).
**Reinforce next:** any feature sharing raw material with the target's own construction
(and anything derived from that feature) must be excluded from model inputs. An inverted
train/test AUC gap (test > train) is itself a red flag worth checking immediately.
**Carries forward, explicit plan:** Monday - drop realized_power/volatility_ratio/
relative_rp from the feature list, re-screen and re-fit on the cleaned set to see what
(if anything) survives as a genuine effect. Adrian also wants to move toward genuinely
deployable models rather than endless target exploration, and flagged (not yet committed)
interest in k-means clustering on trend features and breakout-validity metalabeling as
possible future directions.

---
## 2026-10-15 | ML Phase - Week 8 Day 4 | Score: ~90% | Difficulty: 5/10 | ~1h
**Covered:** full ~18-feature set assembled, RF and XGBoost tuned via `RandomizedSearchCV`
+ `TimeSeriesSplit` with deliberately bounded grids (checklist from Week 5-6 lessons applied
proactively, not re-derived). Both models showed tiny train/test gaps (RF: 0.560/0.541,
XGBoost: 0.560/0.550) - textbook healthy generalization, zero overfitting. One interpretive
slip corrected: read AUC≈0.55 as "55% detection chance" - conflates AUC's ranking-probability
meaning with a practical hit rate; AUC near 0.5 means near-zero real ranking power regardless
of framing. Feature importances showed no dominant feature in either model (all 0.02-0.10) -
correctly read as "no principled trim decision possible," not forced into a narrative.
**Real outcome - genuine negative result:** a full week of research-grounded feature
engineering (14 new features, individually screened, several with real univariate effects)
plus two properly-tuned models landed at essentially the SAME weak result as Friday's thin
4-feature baseline. Strong evidence the bottleneck is the TARGET (direction/continuation at
M15 horizon from OHLC features) rather than feature count or tuning quality - Adrian reached
this independently, citing parallel research pointing the same way.
**Reinforce next:** AUC's precise meaning (ranking probability between a random pos/neg
pair) vs. informal "percent chance of catching X" - recurring soft spot, though the instinct
to flag the surprising result himself was the valuable part.
**Carries forward, agreed plan:** pivot to a volatility target (does realized volatility
rise/fall after an extreme event) instead of direction/continuation, on the same feature
set - grounded in this week's own literature finding that volatility clustering is far
better-established than direction predictability.

---
## 2026-10-14 | ML Phase - Week 8 Day 3 | Score: ~90% | Difficulty: 6/10 | ~2h
**Context:** Adrian brought a well-organized, 13-feature research list overnight, all
variants/companions of realized_power. Today built the 7 that work directly from OHLC
without long lookback windows: Efficiency Ratio, Concentration, signed semivariance
asymmetry (SJV), Relative RP, Center of Mass, Wick-to-Close ratio, Wick Rejection Asymmetry.
**Covered:** all 7 formulas correctly implemented; honestly flagged using LLM assistance on
Center of Mass specifically (hardest, most unfamiliar formula). Real bug caught and fixed
same-session: first `center_of_mass` implementation rolled over raw `close` instead of
absolute 1-bar returns - wrong quantity entirely. Fixed and re-screened: p=0.018, d=-0.089.
**Screening results:** `sjv_10` (d=0.160) and `efficiency_ratio_10` (d=0.159) strongest of
the batch; `wtc_10` (d=-0.145) and corrected `center_of_mass` (d=-0.089) weaker but real;
`wra_10`/`relative_rp` borderline; `concentration_10` genuinely dead (p=0.966). None beats
realized_power's own d=0.250 individually, as expected for derived features - correctly
read as still useful since several independently-reasoned small effects can stack in a
nonlinear model.
**Reinforce next:** double-check which exact series feeds a rolling/apply operation when
implementing a formula from a spec - today's bug ran silently without error.
**Carries forward:** RF vs XGBoost on the full ~10-11 feature set. Remaining research-list
features (bipower variation, multi-scale L1 variance ratio, clustering, gap-share,
volume-based) stay deferred.

---
## 2026-10-13 | ML Phase - Week 8 Day 2 | Score: ~95% | Difficulty: 5/10 | ~1h30
**Covered:** Task 0 - fixed OTF sign convention (now matches stated definition); also
independently decided inside bars should carry forward the current streak rather than
reset to 0 - a defensible, explicitly-flagged design call. Task 1 - built 4 mechanical
features mirroring the pullback project (otf_streak_at_event, atr_trend,
regime_duration_so_far_mins, day_of_week). Task 2 - Mann-Whitney screen found only
otf_streak significant (p=0.011, d=0.106, now visible after Task 0's sign fix - the
unfixed version yesterday looked flat).
**Valuable mid-session detour:** asked directly whether univariate screen-and-drop is
actually sound DS practice or risks misleading conclusions. Resolved: real practice, but
dropping on a flat univariate p-value risks losing interaction effects a model could still
use - appropriate as a pre-filter at large feature counts, not warranted at this project's
scale (4-7 features); better used as interpretive context after modeling. Led to a good
plan change: research-grounded feature building today instead of modeling on a thin set.
**Task 3 (added mid-session) - best result of the week:** researched and built
`volatility_ratio`, `realized_power` (sum of absolute short-interval returns), and
`variance_ratio_10` (Lo-MacKinlay-style trend/reversion test) - one clarifying exchange
needed to correctly implement variance-ratio (window-size comparison vs.
aggregation-comparison), corrected cleanly. Result: `realized_power` is the STRONGEST
feature found all project (p=0.000002, d=0.250 - more than double otf_streak's effect) -
correctly read as a direction to build more variants/proxies of, not a one-off win.
**Reinforce next:** none new - today's one conceptual slip was resolved on first
correction.
**Carries forward:** RF vs XGBoost tomorrow on a genuinely richer, partly
literature-grounded feature set (7-8 features), with `realized_power` as the clear
standout to highlight regardless of model choice.

---
## 2026-10-12 | ML Phase - Week 8 Day 1 | Score: ~90% | Difficulty: 5/10 | ~1h10
**New week plan agreed:** feature-set expansion for the continuation target + RF vs
XGBoost comparison (Tue-Wed), building toward Adrian's explicit goal of more deliberately
engineered, research-grounded features and "dojebane modele," not staying at one-feature-
at-a-time indefinitely. Today: dedicated iterative-function practice (Thursday's
self-identified gap), applied to a new feature - OTF (One-Time Framing, a Market
Profile/Jim Dalton concept, verified via research - not an academically-studied signal like
ADF/Hurst, a practitioner concept to test empirically).
**Covered:** Task 1 - worked example (consecutive-close streak function), tested on a
hand-worked list before real data, clean. Task 2 - real bug in the OTF streak function:
a `=-`/`=+` typo plus, more importantly, neither branch actually referenced
`otf_streaks[i-1]` to accumulate, collapsing every streak to a flat -1 regardless of true
run length. Caught via a sharp, correct instinct ("czy nie powinny się sumować do -2, -3")
rather than accepting a plausible-looking wrong output - fixed to properly accumulate.
One remaining inconsistency flagged for later: sign convention ended up inverted relative
to the session's own OTF-up/down definition. Task 3 - merged the feature, boxplot vs
target_continued, honestly read as showing little difference with some outliers - no
overclaiming on a weak first look.
**Reinforce next:** sign-convention consistency across branches of a multi-branch stateful
function - check against the concept's own definition, not just that magnitude accumulates.
**Carries forward:** Tue-Wed feature-set expansion + RF/XGBoost comparison, per the agreed
week plan.

---
## 2026-10-02 | ML Phase - Week 6 Day 5 | Score: ~88% | Difficulty: 5/10 | ~1h15
**Covered:** Task 1 - half-life table across 7 window sizes (20-200 bars), smart batched
dropna to avoid unnecessary row loss, correct monotonic read (8.7 bars at window=20 up to
93.4 at window=200). Resolved what 22-33 bar half-lives mean practically: ~5.5 hours at M15,
so a reversion strategy's holding horizon should be hours, not days or minutes. Task 2 -
built a volatility-normalized z-score feature; unprompted ran `scipy.stats.normaltest`
(p≈1.3e-111) to formally reject normality despite a bell-shaped-looking histogram (fat
tails) - a genuinely sharp, self-directed verification instinct, not asked for. Explored
percentile thresholds before picking a cutoff.
**Task 3 - real open finding, not yet resolved:** built forward-looking `future_return_20`
target, split by z-score group. Numbers point the OPPOSITE direction from mean-reversion:
z<-2 (unusually low) showed mean future_return=-0.226 (continuing down), z>2 (unusually high)
showed +1.008 (continuing up) - reads as MOMENTUM, directly in tension with Task 1's ADF/
half-life support for reversion. Adrian's own interpretation didn't match the sign of his own
numbers - caught together. Adrian explicitly asked how to verify this rigorously without
eyeballing bias - correctly identified a formal test (Mann-Whitney) as the right tool,
deferred to tomorrow rather than rushed.
**Reinforce next:** none new - genuinely strong independent statistical instincts this
session.
**Carries forward (priority):** run Mann-Whitney on future_return_20 between z<-2/z>2/normal
groups to get a real p-value and effect size. If momentum over reversion is confirmed at this
horizon, that's a real pivot for the whole research direction - treat as a serious finding,
not something to explain away.
**Two sharp follow-up points raised by Adrian after the session closed (both valid, carry to
tomorrow):** (1) the ±2 z-score threshold was arbitrary - the real edge might live further
out in the tails (top/bottom 1-10%), worth testing more extreme cutoffs, not just ±2.
(2) gold trended upward over most of this dataset's history, so raw `future_return_20` is
likely contaminated by that global drift regardless of z-score group - every group would
show a positive bias just from the trend, which could fully explain the apparent
"momentum" result. Fix: measure future return relative to the (also-drifting) rolling mean,
or subtract the sample's average return as a baseline, before comparing groups - this may
resolve the Task 3 contradiction entirely, since ADF/half-life were computed on `deviation`
(which already nets out the drift via the rolling mean) while `future_return_20` was raw
price difference (which does not).

---
## 2026-10-01 | ML Phase - Week 6 Day 4 | Not scored (process-correction session) | Difficulty: 3/10, Usefulness: 3/10 | not tracked
**What happened:** before starting tasks, Adrian raised two direct, substantive corrections
about how yesterday's "lighter day" adjustment was applied. No code was written - both
Hurst-fix and shorter-window half-life tasks deferred to tomorrow.
**Correction 1:** scaling back Week 6 Day 3's overload (8-9/10 difficulty) was done by
cutting almost all hands-on pandas/aggregation work, not just new concepts - "I'd like to be
able to practice pandas aggregations/rationale + stats/ML in some scope every single day...
It's not how I like to work." Lighter ≠ less practice volume; it should mean fewer NEW
concepts while keeping substantial hands-on work. Saved to memory
(daily_pandas_ml_floor.md).
**Correction 2:** clarified his actual gap with ADF/Hurst/half-life is the underlying
MECHANISM (why a regression slope becomes a reversion speed, why log-log fitting measures
persistence), not the interpretation of results (which he's fine with). When offered a
session unpacking the mechanics with a worked example, explicitly declined - interpretation-
level understanding is sufficient and intentional for this class of tool, consistent with his
long-standing math-level preference. Saved to memory (stats_interpretation_not_mechanics.md)
as an explicit, confirmed boundary.
**Carries forward:** Task 1 (Hurst on deviation, fixed `kind='change'`) and Task 2 (half-life
+ ADF on a 50-bar window) both still pending - to be done tomorrow with real pandas/
aggregation work included, not stripped out.

---
## 2026-09-30 | ML Phase - Week 6 Day 3 | Score: ~85% | Difficulty: 8-9/10 (felt harder than warranted) | not tracked
**New direction:** pivoted from the pullback classifier (RF confirmed as better model,
closed) toward mean-reversion research. Research established the standard toolkit - ADF
(stationarity), Hurst Exponent (needs hundreds of obs/window - ruled out per-block
computation, requires a new rolling-window pipeline on the continuous M15 series), and
half-life via AR(1).
**Covered:** Task 1 (ADF) - fully correct: built `deviation = close - rolling(200).mean()`,
ran `adfuller()`, correctly parsed its awkward tuple output, correctly read p=0.0 as
rejecting the random-walk null - real evidence of mean-reversion at a 200-bar window. Task 2
(Hurst) - one clear, fixable issue: ran `hurst.compute_Hc` on raw `close` (H=0.63, trending)
instead of the `deviation` series used elsewhere - answers a different question (long-run
price trend) than Tasks 1/3 (local mean-reversion), not a conceptual error. Task 3
(half-life) - fully correct OLS/AR(1) implementation, half_life=93.4 bars; undersold by
Adrian's own "I have no idea" comment - missing only the final interpretive step (93.4 bars
exceeds the 5-60 bar tradeable range from research), done together afterward.
**Verdict so far:** mean-reversion is real at a 200-bar window but likely too slow to trade
- worth testing a shorter window next.
**Process note:** this was genuinely dense, multi-layered statistical material delivered in
one 3-task session, denser than the track's usual pacing - difficulty rating reflects a real
overload experience, not poor output (2/3 tasks fully correct including interpretation).
Should split content this dense across two sessions going forward.
**Reinforce next:** always verify WHICH series (raw vs. derived/deviation) a statistical
test actually runs on.
**Carries forward:** Task 4 (session-aware realized volatility + two honestly-labeled
"gamma-like" proxies - price acceleration, abnormal volume) deferred to tomorrow, unstarted.
Also worth retrying Hurst on a shorter window once corrected to run on deviation.

---
## 2026-09-29 | ML Phase - Week 6 Day 2 | Score: ~80% | Difficulty: 3-4/10 | ~1h
**Covered:** Task 1 - gave XGBoost a fair, bounded-grid `RandomizedSearchCV` tuning pass
(TimeSeriesSplit, correct predict_proba scorer, evaluated on real test set). Result: test
AUC 0.754 (essentially tied with RF's 0.758), train AUC 0.889 (gap ~0.135 vs RF's near-zero)
- overfitting tendency persists even after fair tuning. Task 2 - `atr_zscore_in_block` still
diluted in tuned XGBoost (0.143, not top feature) vs dominant in RF (0.365) - confirms
yesterday's hypothesis with a FAIR comparison instead of an unfair one (tuned RF vs untuned
XGBoost), upgrading it from guess to tested conclusion.
**Task 0 (B2, second pass):** closer than before but still leaned on "more room to pick
evidence" rather than measurement precision. Worked through a coin-flip analogy (10 flips
can show 70% heads on a fair coin by noise; 10,000 flips reliably lands near true 50% - the
coin never changes, only measurement precision does). Adrian's own restatement afterward was
noticeably closer. Deliberately not over-drilled today - will resurface in a different stats
context per the "repeat across contexts" rule, not the same one repeatedly.
**Process note:** Adrian framed the session as "not a massive success" - reframed together: a
fair experiment confirming yesterday's hypothesis IS a real result, not a null outcome, even
when the headline number barely moved.
**Carries forward:** RF confirmed as the better-suited model for this feature set (one
dominant feature, several weak) via a fair comparison. No open model-comparison threads
remain unless new features change the picture. Next direction (Adrian's choice): pivot to
researching mean-reversion - a short research pass on how it's typically studied, then
deciding what features/target/model make sense, before writing any code.

---
## 2026-09-28 | ML Phase - Week 6 Day 1 | Score: ~85% | Difficulty: 5/10 | ~1h30
**Covered:** Task 1 - consolidated Friday's bounded RF pipeline (test AUC 0.758, train 0.733,
test slightly above train - no overfitting, atr_zscore_in_block still dominant at 0.365
importance). Task 2 - first XGBoost attempt, untuned/default-ish params, underperformed RF
on both AUC (0.70-0.71 vs 0.758) and train/test gap (0.20-0.24 vs near-zero).
**Fair pushback (valid):** closing question asked to explain why lower learning_rate + more
trees increased overfitting without ever teaching the underlying mechanism (total fitting
capacity ~ n_estimators * learning_rate) - violated this track's own "new technique = worked
example first" rule; Adrian correctly called it out rather than guessing blindly. Explained
directly afterward.
**Strong independent synthesis (unprompted):** correctly connected RF's parallel-independent-
trees vs XGBoost's sequential-error-correction architecture to why XGBoost's feature
importances were far more spread out (atr_zscore_in_block's dominance gets "used up" early,
later trees hunt elsewhere). Proposed RF-favors-one-standout-feature /
XGBoost-favors-several-strong-features as a hypothesis - refined together: true for today's
small, untuned setup specifically, not a safe general claim (XGBoost often beats RF on
single-dominant-feature problems once properly tuned).
**Still shaky:** B2 quiz gap (why large samples produce tiny p-values) not yet fixed after
one more pass - still framed as "more room to differ" rather than shrinking standard error
via 1/sqrt(n). Quick recheck needed next occurrence, not a full task.
**Carries forward:** XGBoost never got a fair tuned shot (RandomizedSearchCV + early_stopping)
- don't draw RF-vs-XGBoost conclusions until it does.

---
## Week 7 summary (2026-10-05 to 2026-10-09)
| Day | Focus | Score | Difficulty |
|---|---|---|---|
| Mon | resolve momentum/reversion contradiction (drift removal) | ~95% | 6/10 |
| Tue | episode-based reversion check, no effect at 20 bars | not scored - negative finding | - |
| Wed | multi-horizon test reveals continuation, not reversion | ~90% | 6/10 |
| Thu | continuation target built, iterative-function-heavy | ~85% | 7/10 |
| Fri | first classifier, weak result, week wrap-up | ~90% | 4/10 |

**Arc:** The week opened by resolving Week 6's momentum/reversion contradiction (gold's
drift contaminated raw future-returns; fixing it confirmed real reversion with large Cohen's
d). Tuesday-Wednesday then stress-tested that conclusion properly at the EPISODE level
(first-crossing only, not every bar of a multi-bar extreme run) across multiple horizons -
and the picture flipped: extreme-high deviations show trend CONTINUATION out to 100 bars,
not reversion, with a weaker/delayed partial reversal on the low side. This is the week's
real headline: two valid, carefully-executed analyses answered different questions and gave
different answers, and the team believed the more rigorous one over the earlier, more
exciting one. Thursday built an actual binary continuation target (mirroring the pullback
project's resumed/recrossed design) - genuinely hard, introducing stateful iterative
functions for the first time this track. Friday's first classifier was honestly weak
(AUC ~0.56) even after a `class_weight='balanced'` attempt - a real negative result, not a
bug, closing the week on the same honest, evidence-first footing it started on.
**New skill gap identified and tracked:** stateful/iterative for-loop functions with
early-exit conditions are genuinely harder for Adrian than vectorized pandas or
comprehensions - flagged by him explicitly, saved to memory
(iterative_function_practice.md) as its own recurring practice category.
**Drift-removal/detrending** finally clicked Friday via a concrete numeric walkthrough,
after not landing earlier in the week - confirmed as standard technique (Bollinger-Bands-
style residual), not an ad-hoc trick.
**Full technical writeup:** `project4_trend_regime/mean_reversion_findings.md` (updated
throughout the week, includes the full Step 1-9 timeline, bugs found and fixed, and the
revised verdict).
**Adrian's explicit ask for the project going forward:** wants an actually useful/successful
model result at some point soon, not just "learned the ML flow" - flagged honestly as
aspirational, market data may not cooperate.

---
## 2026-10-09 | ML Phase - Week 7 Day 5 | Score: ~90% | Difficulty: 4/10 (week: 6/10) | ~45 min
**Covered:** Task 1 - baseline `LogisticRegression` on the continuation target, test AUC
0.561 (barely above coin-flip), honestly reported as weak rather than dressed up.
Coefficients correctly read: `direction` dominant (0.303), `atr14` secondary (0.104),
`hour`/`abs_z_score` negligible. Task 2 - default-threshold model got 0.0 precision/recall
on the minority (reversed) class, correctly self-diagnosed and confirmed (83 real reversed
instances existed in test, ruling out a split bug). Independently tried
`class_weight='balanced'` unprompted - AUC unchanged, precision/recall improved slightly to
0.114/0.061 but still weak.
**Real outcome:** this specific feature set does not carry enough signal for the
continuation target - a genuine, honestly-reached negative result, consistent with the
broader pattern from the pullback project.
**Drift-removal fix finally landed:** Adrian flagged not understanding it in Thursday's
wrap-up; resolved in-session with a concrete numeric walkthrough (gold drifting $1/bar means
raw future-return always carries +$20 over 20 bars regardless of real reversion/continuation
behavior; measuring against the rolling mean nets the shared drift out) - confirmed as a
standard technique (detrending / Bollinger-Bands-style residual), not an ad-hoc trick.
**Reinforce next:** light re-touch on drift-removal/detrending in a different context later
(per his own stated preference for repetition across contexts). Continue deliberate practice
on iterative/stateful functions and vectorized-pandas alternatives (flagged Thursday).
**Carries forward, explicit ask:** wants a genuinely useful/successful model result at some
point, not just "learned the flow" - flagged as aspirational, honestly caveated that market
data may not cooperate.

---
## 2026-10-08 | ML Phase - Week 7 Day 4 | Score: ~85% | Difficulty: 7/10 | ran late, not tracked
**Covered:** built the continuation-vs-reversion target (Task 1), the day's main goal.
Required heavier scaffolding than planned - writing stateful, forward-walking functions
(`check_continuation_high`/`check_continuation_low` with early-exit conditions) was
mechanically new, distinct from this track's usual vectorized/comprehension pandas work.
Resolved along the way: an `.apply()` misuse needing a positional argument it can't supply
(fixed by pulling event positions into a list, looping, collecting into list-of-dicts ->
DataFrame), an unnecessary `ref_close`/`ffill`/`dropna` sequence that silently trimmed
starting rows without breaking the final result, and merging two per-episode target tables
plus feature columns back via `event_idx`.
**Result:** working target - 2113 resolved high-episodes (~88% continuation), 1867 resolved
low-episodes (~85% continuation) - consistent with yesterday's finding that both directions
lean toward continuation, high side slightly more so.
**Real, specific gap named by Adrian himself:** stateful/iterative function-writing (loop
carrying state, early-exit conditions) is genuinely harder than vectorized pandas or
comprehensions for him, despite a long Python history - wants dedicated, regular practice on
this specific pattern. Saved to memory (iterative_function_practice.md) as its own practice
category, scaffolded with worked examples first.
**Reinforce next:** stateful for-loop functions with early-exit conditions - plan dedicated
practice, separate from the comprehension/groupby rotation.
**Task 2 (feature table) and Task 3 (split + baseline) - both completed:** merged high/low
target tables with `direction`, attached `hour`/`atr14`/`abs_z_score` via `event_idx`. Overall
continuation rate 86.6% (consistent with per-side 88%/85% from Task 1). Time-aware 80/20
split by `et_time`; baseline class balance 83.6% continued / 13.4% reversed - correctly
noted as less extreme than the pullback project's 95/5 resumed/recrossed imbalance.
**Carries forward:** first classifier fit on `all_targets_df` tomorrow.

---
## 2026-10-07 | ML Phase - Week 7 Day 3 | Score: ~90% | Difficulty: 6/10 | not tracked
**Covered:** Task 1 - rebuilt yesterday's episode fix cleanly, matching counts (2198 high,
1953 low episodes). Task 2 - real bug caught via healthy suspicion: a multi-horizon
comparison table's "start" column accidentally duplicated the N=100 column (stale loop
variables reused across iterations) - fixed, revealing a clean monotonic pattern:
high-episode deviation grows steadily from +11.65 (start) to +15.27 (N=100); low-episode
deviation deepens to -14.60 at N=20 then partially reverses to -12.75 by N=100. Task 3 -
correctly reframed this as evidence of trend CONTINUATION (not reversion) on the high side,
with a weaker/delayed/asymmetric partial pullback on the low side, with appropriate
epistemic humility about the surprising result.
**Real outcome (genuine pivot, not a failure):** Week 6's "confirmed reversion" and this
week's "looks like continuation" aren't contradictory - Week 6 counted every bar of
multi-bar extreme runs as separate events (averaging a move's start with its middle), this
week isolates the first crossing only. Both are valid answers to different questions; the
episode-based framing is more useful for an actual predictive target. Full timeline, the bug,
and the revised verdict documented in `project4_trend_regime/mean_reversion_findings.md`.
**Reinforce next:** verify every value in a hand-built table traces back correctly,
especially inside loops reusing variable names across iterations.
**Carries forward (agreed plan):** pivot target definition from "predicts reversion" to
"predicts continuation" (mirrors pullback project's resumed/recrossed design), treat high/low
asymmetry as a likely required feature, same feature-engineering + tuning workflow as the
pullback classifier.

---
## 2026-10-06 | ML Phase - Week 7 Day 2 | Not scored - real negative finding | ~70 min (Task 1 only)
**Covered:** attempted to define an actual classification target from the confirmed
mean-reversion signal. First per-ROW attempt (all `|z_score|>2.5` rows) showed deviation
GROWING, not shrinking, over 20 bars - looked like anti-reversion, but Adrian correctly
suspected his own interpretation before accepting it.
**Real issue found and fixed:** `z_score > 2.5` can stay true for several consecutive bars -
counting every bar as a separate event averages a move's START with its MIDDLE, which
structurally can't show reversion. Fixed with proper episode detection (first bar of each
continuous extreme run only), mirroring the pullback project's `block_id` pattern.
**One bug along the way:** `.apply(lambda x: ...)` referencing the full column's `.shift()`
inside the lambda (receives only a scalar per call, doesn't work as intended) plus an
`&`/`==` operator-precedence trap (same class of bug as before) - resolved by switching to a
fully vectorized boolean expression (`is_extreme & ~is_extreme.shift(1, fill_value=False)`).
**After the fix - genuine negative result:** even with correct episode-based events, the
pattern persisted - deviation at +20 bars was STILL larger in magnitude than at the event
bar. This is a real, methodologically sound finding for the 20-bar horizon specifically, not
an artifact of the row/episode issue (now ruled out).
**Correctly not treated as defeat:** rather than conclude "no mean-reversion," proposed
testing multiple forward horizons (5/10/20/50/100 bars) before any final verdict - the
20-bar choice was always arbitrary. Tasks 2-3 (feature table, baseline) correctly deferred
until the target itself is solid.
**Reinforce next:** `.apply()`+lambda referencing the full column instead of the scalar
passed in - vectorized boolean comparisons should be the default for "differs from previous
row" logic. `&`/`==` precedence still needs explicit parentheses every time.
**Carries forward (priority):** multi-horizon episode-based reversion table (5/10/20/50/100
bars) before deciding whether to continue this thread or pivot direction.

---
## 2026-10-05 | ML Phase - Week 7 Day 1 | Score: ~95% | Difficulty: 6/10 | ~80 min
**Covered:** resolved Friday's momentum/reversion contradiction definitively. Task 1 -
rebuilt comparison using `future_deviation_20` (relative to rolling mean) instead of raw
price change - sign flipped completely from Friday (z<-2 now -14.82, z>2 now +14.02),
confirming drift was the real cause of the earlier apparent momentum. Task 2 - threshold
sweep (1.5-3.5) showed a clean monotonic strengthening of the reversion effect at more
extreme thresholds, confirming the "edge lives further in the tails" hypothesis from Friday.
Task 3 - Mann-Whitney gave p=0.0 everywhere (expected at this sample size), but Adrian
correctly recognized this says nothing about effect STRENGTH, independently fetched and
implemented Cohen's d (mechanically correct, pooled std with ddof=1) without being asked -
found medium-to-large effects (d=0.71-0.75 above threshold, d=-0.80 to -0.92 below),
unusually strong for financial data, and flagged the below/above asymmetry unprompted.
**Verdict:** real, large-effect mean-reversion signal confirmed in XAUUSD M15 at extreme
(2.5+) z-score thresholds once drift is removed - a solid, verified foundation for the next
build phase.
**Scope correction (important, saved to memory):** Adrian initially asked about this from a
trader's angle (strategy testing, stop sizing) then explicitly self-corrected - this repo is
for learning pandas/stats/ML, not building/validating trading strategies; interesting
trading ideas are his own business to pursue elsewhere. Reframed in ML terms instead:
define an actual classification/regression target from the confirmed signal (mirroring the
P(resumed)/P(recrossed) design from the pullback project), treat time-stability as a
feature-engineering/data-quality question rather than strategy robustness, and treat the
below/above asymmetry as a question of whether `direction` needs to be a model feature.
**Reinforce next:** none new - "verify before modeling" and "significance vs effect size"
habits applied proactively in a brand new context, unprompted - a real sign of automaticity.
**Carries forward:** define the ML target/features for the mean-reversion signal next,
following the same workflow already used for the pullback project.

---
## 2026-10-04 | ML Phase - Week 6 Weekend Quiz | Score: ~96% | 24 min
**Format:** transfer-question format, same as recent weeks - judging whether an approach
generalizes to a new scenario. 8 questions across fair model comparison, mean-reversion
toolkit on a new instrument, the momentum/reversion contradiction, and judgement.
**Strong throughout:** A1/A2 correctly reasoned fair-comparison discipline and connected
XGBoost's spread-out feature importances to its architecture, with an honest caveat about
limited testing. B2/B3 correctly applied the tradeable half-life benchmark and gave a
thorough, multi-factor answer on what else determines a good trade (costs, SL/TP, signal
frequency, lookahead bias). C1/C2 correctly named the global-drift confound and reasoned
well about edges living in more extreme tails. D1 connected threshold-shopping to data
mining/parameter-grid risk and proposed checking neighboring-threshold stability as a
safeguard - a genuinely sound, professional-grade idea. D2 correctly argued weak features
dilute rather than get rescued by a model.
**Gap:** B1 had the right instinct (raw price Hurst answers a different question than local
mean-reversion) but the explanation was imprecise ("standard error over time" isn't quite
the mechanism) - worth a cleaner restatement sometime, not urgent.
**Carries forward:** Monday's priority remains fixing the Week 6 Day 5 momentum/reversion
puzzle (drift-adjusted future returns, more extreme z-thresholds, formal Mann-Whitney test).

---
## Week 5 summary (2026-09-21 to 2026-09-25)
| Day | Focus | Score | Difficulty |
|---|---|---|---|
| Mon | coefficient interpretation, honest re-baseline, new leakage pattern | ~85% | 5/10 |
| Tue | 3 new features, verify-before-model with Mann-Whitney | ~75% | 5-6/10 |
| Wed | Cohen's d, RandomForestClassifier, overfitting check | ~95% | 5/10 |
| Thu | RandomizedSearchCV, TimeSeriesSplit, fix scorer bug | ~85% | 5/10 |
| Fri | 10-feature set, RF regularization toolbox, week wrap-up | ~90% | 4-5/10 |

**Arc:** Week opened by closing two Week 4 weekend-quiz gaps (coefficient interpretation,
pre-split-statistics leakage) and re-baselining honestly after finding `same_candle_pullback`
was a structural leak. Spent the rest of the week on feature engineering discipline
(verify-before-model with Mann-Whitney + effect size, not just p-values) and a full arc on
RandomForest: default RF badly overfit, RandomizedSearchCV + TimeSeriesSplit fixed it once a
`make_scorer` probability bug was caught (3rd occurrence of the predict-vs-predict_proba
pattern, this time inside a search wrapper), and Friday closed with independently-verified
proof that a deliberately-bounded parameter grid beats a wide one at roughly the same test
score but far less overfitting. `atr_zscore_in_block` emerged as the standout feature.
**Growing pattern, named explicitly to Adrian:** increasing self-directed verification -
catching suspicious results and re-testing hypotheses unprompted, not just completing tasks.
**Project-level view (Adrian's own framing):** this resumed/recrossed target is treated as a
skills-building vehicle (model handling, regularization, leakage discipline), not a search
for real trading edge - he wants to think separately, over the weekend, about a
higher-conviction research direction for actual trading use (longer horizon, hardware-
realistic, grounded in published findings) - a distinct conversation from this project.
**New CV-portfolio-project discussion:** explored several directions (powerlifting/training
logs - no viable public dataset for training methodology; several alternative domains
offered) but nothing landed - paused, to revisit only when a concrete angle actually excites
him, not forced.

---
## 2026-09-25 | ML Phase - Week 5 Day 5 | Score: ~90% | Difficulty: 4-5/10 | ~1h30
**Pre-session pushback (valid, incorporated):** Adrian rejected treating RF-vs-LR near-tie
as a close-the-topic decision - wants genuine RF mastery, not a one-shot comparison. Also
wanted a noticeably bigger feature set (10, not 3) and was candid this target
(resumed/recrossed) is likely low-ceiling overall, valuing the project as a model-handling
skills vehicle rather than an alpha search - separately wants to think over the weekend about
a more promising, longer-horizon, hardware-realistic trading research direction (own topic,
not this project).
**Covered:** Task 1 - built 10 mechanical features, including `atr_zscore_in_block`
(per-block mean/std via `.groupby().transform()`), which became the standout feature all
session. Task 2 - proactively wired up `RandomizedSearchCV` unprompted; got train AUC=0.988
despite proper search+CV and asked "why/how" rather than shrugging - resolved: search only
guards against tuning-on-test, not against picking an overly complex model when the grid
allows one (wide max_depth/max_leaf_nodes let it pick a config that scored well on CV while
still overfitting). Task 3 - unprompted follow-through: manually tightened the grid
(max_depth=5, max_leaf_nodes=5), got test AUC 0.750 (barely below 0.760) but train AUC
collapsed to 0.738 (gap 0.228 -> ~0.012) - a clean, self-generated demonstration that similar
test performance can come from a far more trustworthy model. Noticed atr_zscore_in_block's
importance rose 0.271->0.407 under the tighter model, correctly linking it to his own earlier
dilution hypothesis. Correctly distinguished max_features (between-tree diversity) from
max_depth/min_samples_split/max_leaf_nodes (single-tree size).
**Reinforce next:** a RandomizedSearchCV parameter grid must be deliberately bounded to
exclude known-overfitting configurations - it is not a safety net by itself.
**Named directly:** growing pattern of self-directed verification (re-running with tighter
params unprompted, questioning suspicious numbers before being told) - a real shift, not
just task completion.
**Carries forward:** weekend quiz keeps the transfer-question format. Separately: Adrian
wants to discuss a higher-conviction trading research direction over the weekend - a
different conversation from this project's daily tasks.

---
## 2026-09-24 | ML Phase - Week 5 Day 4 | Score: ~85% | Difficulty: 5/10 | ~1h
**Covered:** Task 1 - correctly explained why tuning against the test set is leakage even
without future data; built/inspected `TimeSeriesSplit` correctly. Task 2 - real, multi-step
bug in `RandomizedSearchCV`'s scorer: `make_scorer(roc_auc_score)` defaults to scoring on
`.predict()` (binary) rather than probabilities - same class of mistake as Week 4 Day 4/Week
5 Day 1, this time hidden inside a search wrapper. Self-diagnosed via suspiciously bad
results (nan best_score_), researched sklearn docs independently, tried the deprecated
`needs_proba=True`, then resolved via `error_score='raise'` revealing the real issue and
switching to current API `make_scorer(roc_auc_score, response_method='predict_proba')`.
Final tuned RF: max_depth=3, min_samples_leaf=10, n_estimators=200, test AUC=0.730 (vs
yesterday's overfit default 0.633, essentially tied with logistic regression's 0.735). Task 3
- briefly compared a pre-fix train AUC (0.9999) against a post-fix test AUC before catching
the mismatch; once corrected, same-model comparison showed train=0.736 vs test=0.730 - gap
collapsed from 0.367 to ~0.006, a clean before/after demonstration of max_depth controlling
overfitting.
**Real takeaway (Adrian's own words):** wants to genuinely master overfitting control in
tree models (RF, XGBoost) - today gave a concrete, single-lever before/after data point.
**Reinforce next:** `make_scorer` needs `response_method='predict_proba'` (not deprecated
`needs_proba`) for probability-based metrics - third occurrence of predict vs predict_proba
confusion, now one layer inside a scoring wrapper. Also: track which model object is live
under a reused variable name after refitting.
**Open for tomorrow:** RF (0.730) vs logistic regression (0.735) now essentially tied -
revisit whether this confirms Week 5 Day 1's "feature set has a low ceiling" finding.
CV-portfolio-project discussion paused this week, no domain/dataset landed on yet.

---
## 2026-09-23 | ML Phase - Week 5 Day 3 | Score: ~95% | Difficulty: 5/10 | ~1h10
**Covered:** Warm-up - clean, correct Mann-Whitney group-vs-group setup with no worked
example needed (bull vs bear ref_atr), including explicitly stating which two groups were
being compared before running the test. Task 1 - Cohen's d as the actual standard effect-size
tool (vs yesterday's informal substitute); had a parenthesization slip
(`sqrt(a+b)/2` vs `sqrt((a+b)/2)`), self-flagged the result as inconsistent with yesterday's
conclusion before being told, corrected to d=-0.36 (small-to-medium effect, consistent with
"significant but weak"). Task 2 - fit `RandomForestClassifier`, got a genuinely interesting
result: default RF scored WORSE (AUC 0.633) than yesterday's logistic regression (0.735)
despite more "balanced" feature importances - correctly reasoned through this rather than
assuming a bug. Task 3 - confirmed train AUC = 1.0 vs test 0.633, a textbook overfitting
signature; raised a mature methodological question about manual hyperparameter tuning vs.
search methods (RandomizedSearchCV/GridSearchCV).
**Reinforce next:** none new - this session's one slip was a one-off arithmetic error, caught
by Adrian's own number sense.
**Carries forward:** RandomForest currently underperforms logistic regression due to
overfitting - natural next step is hyperparameter tuning via a proper search method.

---
## 2026-09-22 | ML Phase - Week 5 Day 2 | Score: ~75% | Difficulty: 5-6/10 | ~1h45
**Mid-session plan change:** original Task 3 (invent a novel trading feature from scratch)
was correctly pushed back on - demands domain expertise Adrian doesn't have and would
realistically be sourced via research, not guessed. Reworked live into 3 mechanical features
from existing columns (`atr_trend`, `pullback_count_in_block`, `block_duration_so_far`), two
sourced from a quick research framing given directly rather than asked of him.
**Covered:** Task 1 - built all three features; first attempt had a real bug shown
transparently (`lambda x: 'positive' if 'ref_atr' > 'prev_atr' else 'negative'` compared
STRING LITERALS/column names instead of column values, same root error in the target
column) - self-corrected to `np.where(df['ref_atr'] > df['prev_atr'], ...)`. Task 2 - first
Mann-Whitney setup compared a feature directly against the target label
(`mannwhitneyu(feature, target)`) instead of splitting the feature into two groups by target
value - same conceptual error as Week 3's EU-vs-RTH setup, not yet automatic in a new
framing. Corrected version: atr_trend p=2.76e-07, pullback_count_in_block p=0.0005 (both
"significant"), block_duration_so_far p=0.849 (not). Task 3 - AUC barely moved (0.735 vs
0.720, +1.2pp); initially read the significant p-values as "these features matter," then
self-corrected cleanly once asked to separate significance from effect size: "statistical
importance does not correspond with the strength of the effect" - a sharp, well-earned
synthesis tying together p-values, coefficients, and near-flat AUC.
**Reinforce next:** quoting a column name vs. referencing its value in lambda/apply; which
two things belong in a 2-sample test (group-vs-group on one variable, never feature-vs-label)
plus significance vs. effect size - both flagged for repeated practice in NEW contexts per
Adrian's own request, not just correction-in-place (saved to memory).
**Raised, not yet discussed:** wants to start a new, CV-portfolio-quality project soon with a
coherent end-to-end flow - deferred to a dedicated conversation, not folded into tomorrow's
tasks without discussion first.

---
## 2026-09-21 | ML Phase - Week 5 Day 1 | Score: ~85% | Difficulty: 5/10 | ~1h20
**Covered:** Closed two quiz loose ends. Task 1 - identified `hour` as second-strongest
coefficient, verified visually via barplot rather than trusting the number alone. Task 2 -
real bug: computed `roc_auc_score` on binarized `.predict()` output instead of
`.predict_proba()`, via variable-name shadowing (correct version computed, then overwritten
a few lines later) - SAME mistake as Week 4 Day 4. Got 0.526 (coinflip), wrongly concluded
"leak was the only signal." Corrected: AUC = 0.720 after dropping `same_candle_pullback` - a
real, moderate drop from 0.877 (leaked), not a collapse to noise. Saved as a tracked
recurring pattern (roc_auc_needs_probabilities.md), since this is now a 2x occurrence.
**Task 3 (new leakage pattern):** correctly reproduced and explained "statistics over the
full dataset before splitting" leakage, then went further than asked - proposed
`.shift(1).expanding()` to compute the statistic incrementally per-row from prior data only,
a stronger solution than what was requested, unprompted. Correctly pushed back on a closing
comment prompt that demanded recalling a specific past project location (violates this
track's own self-contained-tasks rule) - resolved by confirming he understands the actual
mechanism distinction (shuffling vs. pre-split full-dataset statistics) well enough to spot
either in new code.
**Task 4:** initially left "basically useless / no predictive power" verdict unrevised after
Task 2's AUC got corrected upward - fixed together: 0.72 AUC is a real, moderate, usable
ranking signal, distinct from (already understood) poor precision/recall at the 0.5
threshold for the recrossed class.
**Reinforce next:** roc_auc_score input type (2nd occurrence, now proactively flagged going
forward). Re-checking downstream conclusions when an upstream number changes mid-session.
**Process note:** avoid recall-a-past-location prompts even in closing reflection questions
- test the underlying distinction directly instead (memory: teaching-style.md updated).

---
## 2026-09-20 | ML Phase - Week 4 Weekend Quiz | Score: ~85% | 13 min
**Format:** New transfer-question format (per Adrian's request from Week 3) - hypothetical
scenarios instead of "what happened this week" recall. 7 questions across imbalanced
classes, time-aware evaluation, reading model output, and judgement.
**Strong:** A1 correctly transferred the class_weight-extremity lesson to an even more
imbalanced scenario (0.3% fraud). A3 gave a precise, well-argued case against accuracy with
correct precision/recall framing. B1 correctly named autocorrelation as the reason to avoid
shuffled splits on time series. C2 produced a strong, correctly-reasoned real-world example
(cancer detection / costly machine failure) for when high-precision/low-recall is the WRONG
tradeoff. D1/D2 both showed sound practical judgement.
**Gaps:** A2 stayed at a general "check if features matter" level rather than naming the
specific piece from Friday - checking whether the top feature is structurally/definitionally
impossible for one class (the same_candle_pullback pattern), not just generically weak. B2
correctly flagged uncertainty rather than guessing - the intended answer was leakage via
statistics computed over the FULL dataset before splitting (e.g. normalizing with a mean/std
that included future/test rows), a distinct leakage type from anything covered this week.
C1 - honest "I'm not sure" on distinguishing what a coefficient's magnitude does and does not
tell you (direction/strength of effect, but never whether that effect is genuine signal or a
structural leak - only checking the raw data, as done Friday with same_candle_pullback, can
tell the difference). Adrian chose to fold C1 into Monday's tasks rather than resolve it now.
**Carries to Week 5 Day 1:** revisit C1 (coefficient magnitude vs. leaking feature) as part
of the day's tasks, plus B2's "full-dataset statistics before split" leakage pattern if there
is room, alongside the one-extra-task-per-day pace increase requested Friday.

---
## Week 4 summary (2026-09-14 to 2026-09-18)
| Day | Focus | Score | Difficulty |
|---|---|---|---|
| Mon | resume/recross target, time-aware split | solid, warm-up stalled | 4/10 |
| Tue | NaN handling, first LogisticRegression | solid, 1 guided correction | 3-4/10 |
| Wed | class_weight vs threshold tuning | solid, 1 terminology fix | 5/10 |
| Thu | ROC AUC, feature signal check | ~87%, 1 real bug fixed | 4-5/10 |
| Fri | AUC-vs-threshold resolved, leakage found | ~90% | 4-5/10 |

**Arc:** Week 3's stop-survival table became Week 4's actual classifier. Baseline logistic
regression showed the minority `recrossed` class (4.4%) was barely learned; class_weight
over-corrected, threshold tuning gave a real but modest improvement, and ROC AUC (once
computed correctly, see Thu's bug) revealed reasonable overall ranking power - but Friday
traced that ranking power to a leaking feature (`same_candle_pullback`, structurally
impossible for recrossed events), not genuine predictive signal on the hard cases. Real
project takeaway, not just a metric exercise: this feature set's apparent performance is
partly illusory and needs rework before being trusted.
**Comprehension warm-up drill** (started this week per Adrian's request) landed well -
dict/list comprehensions, zip, nested dict-of-lists all handled increasingly cleanly across
the week, with only minor stumbles (composing two operations in one expression).
**Requested for Week 5:** one extra task per day (pace felt slightly slow this week).

---
## 2026-09-18 | ML Phase - Week 4 Day 5 | Score: ~90% | Difficulty: 4-5/10 | ~45 min
**Covered:** Resolved the AUC-vs-threshold puzzle from Day 4. Split test-set predicted
P(resumed) by ACTUAL outcome: median 0.991 for true resumed vs. 0.760 for true recrossed -
a real, measurable gap (explains the 0.877 AUC), but both medians sit above the 0.5 cutoff
(explains why precision/recall at that threshold stayed poor) - resolves the puzzle cleanly.
**Real finding (independent):** checked `same_candle_pullback` for recrossed rows - 0% occur
there, ever. Correctly self-identified this as data leakage, refined together: not
future-leakage, a structural leak from the feature's own definition (a recross requires a
non-beating candle, so same-candle-resumption and recrossed are mutually exclusive by
construction). Means the model's apparent skill concentrates entirely on the ~52% of
"trivially easy" resumed events, not the genuinely hard cases. One imprecision: attributed
high AUC partly to class imbalance itself - AUC is balance-insensitive by construction; the
real driver was the leaking feature.
**Week 4 summary:** most valuable concepts named as threshold tuning, class_weight, ROC AUC,
baseline comparisons together; warm-ups praised for locking in syntax over repeated exposure.
All of this week's ML content still called "shaky without support" - expected at this stage.
Pace felt a bit slow - requested one extra task per day starting next week.
**Carries forward:** `same_candle_pullback` must be dropped or modeled separately next time
a classifier is built on this feature set, since it lets the model shortcut on the easy
majority and never engage with the hard cases.
**Reinforce next:** composing two pandas ops in one expression (boolean condition then
aggregate) - today's warm-up stumble. AUC's actual relationship to class imbalance.

---
## 2026-09-17 | ML Phase - Week 4 Day 4 | Score: ~87% | Difficulty: 4-5/10 | ~1h
**Covered:** Checked whether the model has real separating power at all, independent of any
one threshold. Task 1 - first ROC AUC attempt fed already-binarized 0/1 predictions
(`>= 0.5` applied before scoring) into `roc_auc_score`, collapsing the threshold-independent
metric down to one cutoff - got 0.571 (near coin-flip), wrongly concluded weak signal.
Caught and fixed together: raw `predict_proba` output (no thresholding) gave 0.877 - a real,
fairly strong ranking signal. Task 2 - `model.coef_` showed `same_candle_pullback` (4.04) and
`direction_int` (0.38) dominating, `ref_atr`/`prior_pullback_depth` near-negligible;
independently cross-checked via raw group medians (resumed vs recrossed), found little
separation there either - solid two-angle verification, done unprompted. Task 3 - correctly
reasoned feature engineering over model-swapping given weak features, and correctly rejected
premature "just accept a low ceiling" - though built on Task 1's pre-fix (wrong) AUC number,
so worth a quick revisit.
**Open question for tomorrow:** how can AUC be strong (0.877, good overall ranking) while
precision/recall at the default 0.5 threshold on the minority `recrossed` class stay poor
(0.26/0.16, from Day 2)? To be worked through with a concrete numeric example, tying together
AUC, threshold choice, class imbalance, and `same_candle_pullback`'s outsized coefficient.
**Reinforce next:** `roc_auc_score` needs raw continuous scores/probabilities, never
already-thresholded 0/1 - and the AUC-vs-single-threshold-performance question above.

---
## 2026-09-16 | ML Phase - Week 4 Day 3 | Score: solid, one terminology correction | Difficulty: 5/10 | ~1h20
**Covered:** Two concrete fixes for yesterday's weak minority-class (recrossed) performance.
Task 1 - `class_weight='balanced'` gave an extreme swing (precision 0.068, recall 1.0 on
recrossed) - correctly self-flagged as suspicious before being told anything. Task 2 -
manual threshold tuning (0.7/0.8/0.9 on P(resumed)) gave a controllable, milder tradeoff.
Task 3 - synthesis table across baseline/class_weight/threshold=0.7; correctly picked
threshold=0.7 as the better practical tradeoff (+2.4pp precision, -33pp recall vs baseline)
and correctly distinguished the two fixes as acting at different levels (what the model
learns vs. how you read its output).
**Correction:** explained class_weight's extreme result as "overfitting" - corrected to
decision-boundary shift from loss reweighting (in-training cost change, not a train/test
performance gap, which is what overfitting actually diagnoses). Restated correctly:
mechanism (higher cost per recrossed mistake -> lower bar to guess recrossed) vs. effect (at
a 1:22 class imbalance, that shift becomes extreme).
**Adrian's request (repeated, unprompted):** wants more comprehension/zip/dict microlearning
drills going forward, independent of any specific day's warm-up content.
**Reinforce next:** overfitting vs. decision-boundary/threshold shift - both "make a model
behave oddly" but have different diagnostics.
**Plan for next session:** SMOTE only if clearly needed - otherwise explore threshold tuning
on a better base model rather than reaching for heavier resampling by default.

---
## 2026-09-15 | ML Phase - Week 4 Day 2 | Score: solid, one guided correction | Difficulty: 3-4/10 | ~1h10
**Covered:** Warm-up scaffold worked well - full worked example of yesterday's exact stuck
dict comprehension, then Adrian reproduced the pattern cleanly on a new column (median
duration_minutes per status) unaided. Task 1 - dropped NaN `prior_pullback_depth` rows
(structural "no prior pullback yet" for first event per block) with correct reasoning
against mean-fill. Task 2 - fit first `LogisticRegression` on the resume/recross target.
**Real finding:** First metric attempt (comparing mean predicted probability to actual class
mean) was an invalid comparison, corrected together. Guided to precision/recall via
`.predict()`; first pass used default `pos_label=1` (majority "resumed", 97% of data) and
got misleadingly good numbers (precision 0.975, recall 0.986) - Adrian correctly sensed
these "didn't make furore" unprompted. Recomputed for `pos_label=0` (minority "recrossed")
after predicting the direction of change first: precision 0.26, recall 0.16 - correctly
interpreted as the model mostly guessing "resumed" and missing 84% of real recrossed cases,
a direct and correctly-reasoned consequence of training on a ~4.4%-minority class with
default settings.
**Adrian's request:** wants to go deeper on imbalanced-classification techniques
(class_weight, decision threshold tuning, resampling/SMOTE), recognizing this as a broadly
important real-world ML problem (fraud, churn, rare-disease detection). Also asked, going
forward, for gradually more tasks/depth per session as topics land well, and for statistics
reasoning to stay woven continuously alongside ML work, not as a separate track (saved to
memory: ml-learning-phase.md).
**Reinforce next:** default `pos_label` in precision/recall and why it misleads under class
imbalance - one clean example is not yet automatic.
**Plan for next session(s):** class_weight='balanced' first, then decision-threshold tuning,
then resampling (SMOTE) if time allows - all measured against today's baseline model.

---
## 2026-09-14 | ML Phase - Week 4 Day 1 | Score: solid on main tasks, warm-up not completed | Difficulty: 4/10 | ~75 min
**Covered:** First step of the resume/recross classification pivot agreed last Friday. Task 1
- built `target_resumed` (drop `unfinished`, 1 if resumed else 0), correctly identified
95.6%/4.4% class imbalance and that a "predict resumed always" baseline would hit ~96%
accuracy - unprompted named precision/recall/F1 as better metrics for this imbalance. Task 2
- feature table (direction via OrdinalEncoder, hour, ref_atr, same_candle_pullback,
prior_pullback_depth), sorted by ref_time, split 80/20 with no shuffling (time-aware, not
random), confirmed non-overlapping train/test date ranges (train ends 2025-08-07, test
starts 2025-08-14).
**New concept:** why a random `train_test_split` would leak future information into training
on time-series data - test set must stay strictly later in time than train.
**Warm-up - real problem found:** dict comprehension attempt failed hard
(`{'atr': [...].values()}` - confused building two parallel lists with a true
key:value-per-iteration comprehension, called `.values()` on a numpy array). Confirmed as a
repeated pattern (same class as Friday's `survival_rates` bug, W2 quiz C3). Agreed: mandatory
5-min comprehension/groupby warm-up every session going forward, difficulty ramping gently
(saved to memory).
**Open items for tomorrow:** `prior_pullback_depth` NaNs (first event per block) not yet
dropped/filled in `feature_df`; comment on why mean-fill would be worse still open. Both to
close before fitting the first classifier.
**Reinforce next:** dict comprehension fundamentals via the new daily warm-up - start with a
full worked example of today's exact stuck point (per-direction mean via comprehension).

---
## 2026-09-08 | ML Phase - Week 3 Day 2 | Score: n/a (hands-on validation) | ~1h20
**Covered:** Fixed the regime-flicker bug from yesterday properly - direction now decided by whether EMA33/EMA144 channels geometrically overlap at all (bull_separated/bear_separated/overlapping), not a point-value sign() on close-based EMAs. Verified the fix eliminates the July 2nd flicker entirely. Then handed the resulting h1_with_regime.csv/m15_with_regime.csv to Adrian to explore independently.
**Adrian's work:** Task 1 - loaded and oriented (30,500 rows, no nulls, 2021-01-04 to 2026-07-17). Task 2 - built contiguous-block lengths via cumsum(), found strong_bull/bear blocks (mean 47/37 bars) meaningfully longer than range_recross (mean 30.5) - numeric confirmation of the visual "trends persist" impression. Task 3 - plotted close price separately per regime, correctly noted bearish price action resembles range_recross more than bullish does, and made a sound methodological call not to over-analyze individual trends as unrepresentative.
**Bug found:** .count() on a filtered DataFrame slice returns a Series (one count per column), not a scalar - worked here only because both columns happened to have equal length after filtering. Correct form is .shape[0].
**Adrian's request:** wants statistics running in parallel with pandas/ML work going forward, not as an afterthought - flagged as equally important as data cleaning/selection for avoiding false conclusions.
**Housekeeping:** removed project4_trend_regime/ from git tracking entirely (script + generated charts) at Adrian's request - stays local only, matches how other generated data/scripts are excluded from this repo.
**Reinforce next:** .shape[0] vs .count() on filtered frames. Tomorrow: pullback-depth target definition, baselines, and start weaving in statistics (normality tests, comparing regime groups) alongside the ML pipeline.

---
## 2026-09-07 | ML Phase - Week 3 Day 1 | Score: n/a (design session) | ~2.5h
**Covered:** New project (project4_trend_regime) - trend regime labeling on XAUUSD via EMA144/EMA33 (high/low) on M15+H1, as groundwork for a pullback-depth quantile regression target. Extensive back-and-forth on regime definition before any modelling.
**Built:** Resample M5->M15/H1, EMA144/33 on high and low separately, 5-category regime label (strong_bull/retracement_bull/strong_bear/retracement_bear/range_recross), bars_since_recross, mtf_aligned_bull/bear flag (H1 vs M15 agreement, kept separate from the regime label per Adrian's request), up_down_range_ratio feature.
**Bugs found and fixed (both via direct numeric inspection of specific candles, not guessing):** (1) close physically inside the EMA144 channel matched none of the four original rules -> silently landed in "undefined" (was 15% of H1 bars). (2) A narrow gap between the strong-trend boundary and the original midpoint-based retracement threshold left another undefined strip. Both fixed by simplifying to two zones (strong vs "everything else on that side, direction resolved by sign(ema33_mid - ema144_mid)") - undefined dropped to 0%.
**Open problem for tomorrow:** sign(ema33_mid - ema144_mid) can flip mid-trend on a trivial pullback because EMA33/144 on (high+low)/2 is a different signal than close - caught concretely at 2026-07-02 01:00 where close dipped 0.76 points below EMA144_high inside an obvious uptrend and the label jumped straight to retracement_bear. Three fix options discussed (separate close-based EMA for direction / carry-forward previous regime on ambiguity / smooth the sign signal) - none implemented yet, decision deferred to next session.
**Process note:** this was almost entirely definition/validation work, not coding - repeatedly checked exact numbers on specific candles rather than trusting aggregate stats, which is how both bugs were caught. Also did a research pass (web search) on which non-directional market patterns have real published support before committing to the pullback-depth direction - landed on it as the most reusable extension of the existing quantile-regression pipeline.

---
## 2026-09-05 | ML Phase - Week 2 Weekend Quiz | Score: 85% | 32 min
**Format:** No notes, no code execution. Part A concepts, Part B walk-forward, Part C code from memory, Part D judgement.
**Breakdown:** A 92% | B 85% | C 75% | D 88%
**Big improvement:** code-from-memory jumped from 25% (week 1 quiz) to 75% - direct result of the daily warm-up drills this week. C1/C2 (QuantileRegressor fit+coverage, correct row-shape for single-row prediction) both perfect.
**Strong:** A5 added an unprompted R:R argument for choosing q80 over q90. B1 gave a concrete real-world example (ES futures 300->7500 pts) for regime drift. D1 and D3 both showed the right practical instinct - silent wrong predictions from column-order mismatches, and wanting the full fold distribution before trusting a model.
**Gaps found:** (1) A2's coverage description was inverted in words ("prediction lower than actual") even though the formula written was correct - definition drifted from the code. (2) A3 explained alpha's effect imprecisely (said it flattens toward "lowest values" rather than shrinking coefficients toward a near-constant prediction). (3) C3 - random.sample() called with broken list-comprehension syntax (`[i for range(len(df)), 5]`); this is the second week in a row he has fumbled random module usage (D4 had randint(1,6) sampling only the first 6 rows) - a real, repeated gap, not a one-off. (4) B4 and D2 both circle around "one split vs many" without naming the actual mechanism (point estimate vs a distribution of outcomes) - understands the practical implication, hasn't fully articulated the underlying reason.
**Carries to next session:** Friday's Task 1 walk-forward coverage anomaly (model and naive baseline both far below target, model coverage below naive in every fold) - diagnosis was deferred, agreed to compare train vs test us_range distributions per fold.
**Reinforce next:** random module (sample vs randint, second occurrence). Precise definition of coverage in words, not just in code. Naming walk-forward's core benefit explicitly: a distribution of outcomes vs a single point estimate.

---
## 2026-09-04 | ML Phase - Week 2 Day 5 | Score: pending (Task 1 diagnosis Mon) | Difficulty: 5/10 | ~75 min
**Covered:** Integrating two things built separately this week - walk-forward loop (D3) and forecast_range() (D4). Task 1: walk-forward coverage, model vs a naive baseline (prev_us_range * 1.3), fold by fold. Task 2: extended forecast_range() to forecast_both(), predicting both eu_range and us_range in one call, six quantile outputs. Task 3: sanity-checked predictions against atr14.
**Strong:** Task 2 - diagnosed and fixed the row-shape bug independently: df.iloc[-1] is a Series, models need 2D input, so df.iloc[[-1]] at the row-slice step is the fix, plain single brackets for column selection after. Reasoned clearly through which of six output numbers matters for pre-session sizing (eu_q80) and why (q50 too aggressive, q90 overkill for the safety it buys). Task 3: correct first move on an implausible result (check for leak, then features).
**Open problem:** Task 1's walk-forward loop is mechanically correct (test['us_range'] as reference, start += test_size) but model_coverage and naive_coverage both came out far below target (~17-23% instead of ~80%), and model_coverage was lower than the naive baseline in every fold - the real anomaly. Suspected train/test regime mismatch, same class of bug as D2's raw-price drift, unconfirmed. Diagnosis plan agreed: compare train['us_range'].describe() vs test['us_range'].describe() per fold.
**Reinforce next:** Task 1 diagnosis first thing Monday, before new material.

---
## 2026-08-27 | ML Phase - Week 2 Day 4 | Score: 82% | ~90 min
**Covered:** Packaging quantile regression into a usable output. Refit on the full dataset (no split), a forecast_range() function returning q50/q80/q90 for one day, plain-language explanation of what the model does and does not promise.
**Result:** Correctly reasoned the train/test-then-refit logic unprompted - test the method on a split, trust it, then let the final model see all data. Tried a QuantileModel class for practice, judged it against six plain lines and kept the simpler version - good self-assessment, not just novelty for its own sake. Rebuilt the full EU/US feature pipeline from a new non-SQL CSV source without getting stuck.
**Errors found:** today_features passed as a bare list instead of a named DataFrame - no order-checking, so a silently wrong prediction is possible if columns are ever reordered. random.randint(1,6) only sampled the first 6 rows instead of the whole dataset, explaining duplicate dates in the output; fixed to random.sample(range(len(df)), 5). Warm-up: start += train_size instead of test_size, invisible at train=test=300 but would break at Monday's 600/125 setup.
**Task 3:** clean plain-language answer - q80 is a frequency guarantee (won't be exceeded 4 days in 5), not a point estimate; correctly named the model's limits (no direction, no exact value).
**Reinforce next:** passing model input as a properly-shaped, named structure rather than a raw list - a bug class that does not throw an error. random module flagged as rusty from disuse.

---
## 2026-08-26 | ML Phase - Week 2 Day 3 | Score: 88% | 80 min
**Covered:** Walk-forward validation. Sliding train/test windows instead of a single split, coverage measured per fold across the full history.
**Result:** q50 0.487, q80 0.797, q90 0.904 mean coverage, all holding target in every fold (q90 range 0.870-0.923). Yesterday's single-split 88.3% confirmed as real rather than luck. LinearRegression 0.634.
**Strong:** Warm-up coverage from memory instantly. Walk-forward loop correct first attempt. Task 2 written as a loop over the quantile list with f-string naming instead of three copy-pasted blocks - unprompted improvement over previous sessions. Chose 300/300 windows over the suggested 600/125 with a sound justification about regime shift. Correctly pushed back on a redundant instruction (the "target" column duplicated information already in the model names).
**Errors found:** test_start recorded train.index.min() instead of test.index.min(), shifting the chart's time axis by 300 days - fixed. Task 3's data check (us_range mean per year) skipped because he did not know how to write it - explained groupby(df.index.year) step by step afterwards.
**Open point:** Three folds is thin for judging stability. 300/125 would yield nine folds from the same data - worth raising when the question is reliability rather than accuracy.
**Reinforce next:** groupby on date parts. Possibly more folds for stability questions.

---
## 2026-08-25 | ML Phase - Week 2 Day 2 | Score: 88% | 56 min
**Covered:** Quantile regression rerun on a clean feature set (no raw price levels). Coverage as the evaluation metric. Four-model comparison with actual values included. Practical per-day output.
**Result:** Coverage landed correctly - q50 50.9%, q80 77.4%, q90 88.3%, ordinary 54.1%. Yesterday's failure was raw eu_open/high/low/close in the features, which drift with the gold price from ~2000 to ~4000 and make the model extrapolate badly.
**Breakthrough:** Warm-up bucket table written from memory correctly on the fourth attempt - per-row MAE and bias, five aggregates, no notes. This was the 25% item on the weekend quiz.
**Errors found:** Linear regression coverage compared against quantile predictions instead of y_test.
**Questions he raised:** why alpha=0 matters (default alpha=1.0 over-regularises to near-constant predictions), whether coverage 1.0 was a bug (no - wrong comparison), whether the model classifies days into quantiles (no - it produces a per-day boundary).
**His feedback:** Formulas must be broken into steps, not given as bare code. Third time raising this - it is the single most repeated correction.
**Reinforce next:** Quantile regression as a finished usable output. Walk-forward validation - does coverage hold over time or only on this split.

---
## 2026-08-22 | ML Phase - Week 1 Weekend Quiz | Score: 62% | 30 min
**Format:** No notes, no code execution. Part A concepts, Part B leakage, Part C code from memory, Part D judgement.
**Breakdown:** A 68% | B 92% | C 25% | D 55%
**Strong:** Leakage is genuinely solid - 92%, all five B1 cases correct with reasoning, B2 and B3 perfect. A4 (train/test gap causes) 95%.
**Gaps found:** (1) R2 defined as "covers 69% of possible results" rather than variance explained vs predicting the mean - negative R2 not precisely understood. (2) bias described as "MAE with direction" - missed that opposite errors cancel, and chose the systematically-biased model for position sizing, which is the more dangerous option. (3) regression to the mean mechanism intuited but not named. (4) Part C code recall 25% - could not write the bucket/bias table from memory despite writing it twice during the week. (5) D2 (normalised target failure) answered "no idea".
**Diagnosis:** Concepts understood, fluency absent. Matches his own feedback from D4 - "I get the ideas, I just don't do everything intuitively without checking".
**Plan for W2:** No re-teaching. 5-minute code-from-memory drill at the start of each session. Main new topic: quantile regression, answering the Q5 problem he has raised independently three times.

---
## 2026-08-20 | ML Phase - Week 1 Day 4 | Score: 78% | Difficulty: 5-6/10 | 60-75 min
**Covered:** Reinforcement, no new concepts. Same four ideas (baselines, buckets, bias vs MAE, WAPE) applied to a new target: eu_range predicted from yesterday's data only.
**Result:** Model MAE 21.24 / R2 0.310 vs best baseline eu_atr14 MAE 23.98 / R2 0.159 - beats it by 11%. Harder problem than D3 (nothing from today available) and still wins.
**Errors found:** WAPE computed from the wrong numbers - used a baseline's test MAE against the train mean, never computed train predictions at all, got 190% and noticed it looked wrong without chasing it. Task 1 leakage question answered as "I dropped them" rather than naming the mechanism. Bias sign convention inverted vs the standard (pred - actual).
**Strong:** Per-row MAE/bias done correctly after D3 correction. Recognised the same Q1-to-Q5 bias pattern independently and explained why a skewed target causes it. Good observation that rolling ATR self-adjusts to regime, which is why it is the hard baseline.
**Adrian's feedback:** All four concepts understood but not yet automatic - needs to check notes. Wants continued reinforcement, difficulty 5-6 is right. Repetition on a new target was the right format.
**Week 1 summary:** 93 / 83 / 78 / 78. Session length down from 3h to 60-75 min after cutting task count from 7 to 3-4 and adding worked examples.
**Reinforce next:** All four concepts again in new contexts. Always compute metrics on train AND test. Leakage mechanism naming, not just removal. Quantile regression for the Q5 problem he keeps identifying.

---
## 2026-08-19 | ML Phase - Week 1 Day 3 | Score: 78% | Difficulty: 6-7/10 | 2h
**Covered:** Baselines as non-models (train mean/median, prev_day, atr14). Error analysis by quantile bucket. Regime shift diagnosis. Normalised target attempt.
**Key result:** Model beats best baseline (atr14) - Adrian could finally see this. WAPE showed train 36.7% vs test 36.9% - model equally accurate in both periods, the MAE jump 4 -> 15 was pure scale artefact from gold 2094 -> 4194.
**Errors found:** MAE computed from group means instead of per-row (that is bias, not MAE). Task 4 compared MAE across different target units without converting back. Feature/target normalisation mismatch - target divided by ATR, features left in points.
**Strong:** Added MAPE unprompted. Asked why not MAPE instead of WAPE - good instinct. Stated openly that WAPE was copied and not understood, which prevented me building on a gap. Spotted the Q5 problem and intuited quantile regression without knowing the name.
**Adrian's feedback:** Concept blocks with worked examples work well, wants more. Concepts need reinforcement across sessions, not one pass. My .apply(lambda) example was too AI-flavoured and unnatural - rewrote using plain .agg().
**Reinforce next:** WAPE (third attempt, different angle). qcut. bias vs MAE. Redo normalisation with features and target in matching units. Introduce quantile idea for Q5 days.

---
## 2026-08-18 | ML Phase - Week 1 Day 2 | Score: 83% | Difficulty: 7-8/10 (too high)
**Covered:** Day split into observation (03:00-09:55 ET) and target (10:00-16:00 ET) windows. Features knowable at 10:00 only. Distribution/scatter/lineplot viz. normaltest -> Mann-Whitney chain. LinearRegression on us_range.
**Result:** Model MAE 14.89 / R2 0.490 on test, beating the best baseline (us_atr14, MAE 18.62) by 20%. Adrian could not see this because the baseline task was unclear.
**Problems / gaps:** Task 5 (baselines) and Task 7 (error buckets) introduced concepts never taught, no worked example - excluded from scoring, moved to next session. Stats (Mann-Whitney, correlations, posthoc) shaky and flagged by Adrian as a priority. Heatmap missing .corr(). qcut created but not grouped. Unnecessary .sample(200) in stat tests. Regime shift in data undiagnosed (us_range mean 11.1 train vs 40.3 test - gold went 2094 -> 4194).
**My errors:** Session was overloaded - 7 tasks, 3+ hours. Three new concepts with no scaffolding. Correlation type unspecified in Task 2. Wrongly hypothesised date-as-feature leakage before checking.
**Reinforce next:** Max 4 tasks. Every new concept: idea -> worked example -> use -> repeat across sessions. Baselines and error analysis properly taught. Stats gets its own dedicated session.

---
## 2026-08-17 | ML Phase — Week 1 Day 1 | Score: 93% | Difficulty: 5/10
**Covered:** ML phase diagnostic on xauusd_m5_et.csv. Load/inspect, session aggregation (03:00-16:00 ET), rolling features with shift(1), groupby aggregations, train/test split, leakage identification.
**Problems / gaps:** Pandas idioms rusty — .mean() on binary column for percentages. Task 5 was badly designed (full daily OHLC makes bullish prediction pure leakage) — Adrian caught this himself and refused to trust 99.5% accuracy.
**Strong:** Leakage instinct excellent. shift(1) in rolling windows correct without prompting. Ranked leakage severity correctly (A > D > C by brutality, C least detectable).
**Corrections to my grading:** hour<=15 filter was correct (hour 16 empty in this dataset); Asia session liquidity claim was unverified — both retracted.
**Reinforce next:** Proper task design where prediction is possible. Volatility/range target instead of direction. Pandas method drilling alongside. Tasks for W1 D2 already written.

---
## 2026-08-10 | Week 11 Day 1 | Score: N/A | Difficulty: N/A
**Covered:** Weekend quiz (92%, 11/12). Feature engineering: london_close_location, london_session_return, normalized_london_range (rolling 14-day ATR with shift), asian_gap, ovn_gap_filled (np.where), prev_day_bullish, prev_day_range, full_day_range, gap_to_range_ratio. daily shape after dropna: 1398x23. consecutive_streak deferred to tomorrow.
**Problems / gaps:** Chain assignment bug (prev_day_bullish overwrote london_bullish — fixed). np.where vs if/else on Series. london_close_location direction convention (high-to-low vs low-to-high).
**Reinforce next:** consecutive_streak, then train/test split and baseline model.

---
## 2026-08-07 | Week 10 Day 5 | Score: N/A | Difficulty: N/A
**Covered:** London/NY session split (03:00-07:59 ET vs 08:00-16:00 ET). Built session OHLC aggregations for both, merged into daily DataFrame. Key findings: London direction has no predictive power for NY direction (49.3% continuation — coin flip). Gap direction + weekday combo shows modest spread (44-54% bullish rate). All simple signals near 50% — consistent with efficient market behavior on spot gold.
**Problems / gaps:** None — clean session.
**Reinforce next:** Feature engineering before ML: gap_to_range_ratio, lag features (prev_day_bullish, prev_day_range), rolling volatility regime. Quiz Saturday.

---
## 2026-08-06 | Week 10 Day 4 | Score: N/A | Difficulty: N/A
**Covered:** Fixed `daily` DataFrame — session_close via `.last()` (not hardcoded 16:25 ET) gives 1425 rows vs 669 before. Added session_high, session_low, daily_range via chained merges. Weekday patterns: Friday/Thursday most active by range, Monday slowest. Bullish rate flat across all days (47-51%) — no directional edge by weekday.
**Problems / gaps:** Chained merge syntax — `.merge([list])` doesn't work, must chain `.merge().merge()`.
**Reinforce next:** Feature engineering for ML model — build feature matrix from daily aggregations.

---
## 2026-08-05 | Week 10 Day 3 | Score: N/A | Difficulty: N/A
**Covered:** Session filtering — Asia dropped (03:00-16:30 ET focus). Daily aggregations: `session_open` (first bar at 03:00 ET), `session_close` (bar at 16:25 ET), `gap_size`, `day_bullish`, `gap_bullish`. Gap analysis: distribution right-skewed (gold upside gaps more frequent). Gap direction has no predictive power for day direction (48.8% vs 49.0% bullish rate).
**Problems / gaps:** None.
**Reinforce next:** Weekday patterns, then feature engineering for ML model.

---
## 2026-08-04 | Week 10 Day 2 | Score: N/A | Difficulty: N/A
**Covered:** HOD/LOD formation by 30-min ET bucket. Used `idxmax`/`idxmin` per `trade_date` to find which bucket forms the High/Low of Day. Key finding: 07:30-09:00 ET dominates real HOD/LOD formation (London + Comex pre-market). 00:00 and 23:30 top the list as artefacts from daily rollover.
**Problems / gaps:** Short session, no weekday patterns yet.
**Reinforce next:** Gap analysis (overnight gap direction vs day direction), weekday patterns, then move to feature engineering.

---
## 2026-08-03 | Week 10 Day 1 | Score: N/A | Difficulty: N/A
**Covered:** Activity analysis section started. Added `candle_range`, `et_hour`, `et_minute` columns. Full-period close price chart, candle range boxplot (outliers visible, scale unreadable without bucketing). 30-min ET bucket column via `dt.floor('30min').dt.strftime('%H:%M')`. Average candle range per bucket — busiest periods identified.
**Problems / gaps:** Bucket assignment took time — pandas rustiness after CD Python task period.
**Reinforce next:** Weekday patterns (task 4), then move to feature engineering for ML. Also: quiz format rethink and ML phase structure to discuss.

---
## 2026-07-31 | Week 9 Day 5 | Score: N/A | Difficulty: N/A
**Covered:** XAUUSD EDA continued. Missing bars deep-dive: naive date_range comparison showed 190k missing bars, then properly broken down by day_of_week and hour — all explained by weekends, daily 17:00-18:00 ET settlement break, and holidays. Installed `pandas_market_calendars`, used CMEGlobex_Gold calendar to cross-reference expected vs actual trading days. Dropped Sunday bars (logically belong to Monday session). 1437 trade_dates in df vs 1430 in CME calendar — 8 holidays where Dukascopy still quotes (Christmas, New Year), 1 missing day (2021-10-15). Data coverage 99.9% complete.
**Problems / gaps:** Volume analysis noted as unreliable (tick volume only, not real market volume) — documented in notebook.
**Reinforce next:** Price overview chart, candle range distribution, time-of-day activity patterns (30-min ET buckets). Quiz format rethink needed for ML phase starting next week.

---
## 2026-07-30 | Week 9 Day 1 | Score: N/A | Difficulty: N/A
**Covered:** Project 2 setup (XAUUSD m5 Dukascopy data). Folder structure created: `project2_xauusd_analysis/` with notebooks, data, requirements.txt, .env.example. SQLAlchemy + psycopg2 connection to DigitalOcean PostgreSQL. Full dataset pulled: 391,955 rows, Jan 2021 to Jul 2026, 8 columns. Dtype cleanup (day_of_week int, trade_date datetime). Gap analysis: all 190k missing bars explained by weekend closures, daily 17:00-18:00 ET settlement break, and ~228 holiday closures per slot. Zero nulls. Data quality confirmed good.
**Problems / gaps:** None — clean session, setup complete.
**Reinforce next:** Price overview chart, candle range distribution, time-of-day and weekday volume/range patterns.

---
## 2026-06-24 | Week 8 Day 3 | Score: N/A | Difficulty: N/A
**Covered:** Sales section annotations added (date-axis annotate pattern with pd.Timestamp). Product grade statistical test dropped — would clutter an already long notebook, visual evidence sufficient. Third part of analysis reworked: overconfident claims removed, key findings trimmed and reordered. Opted for logical minimalism — facts over speculation. Notebook considered near-ready for publication.
**Problems / gaps:** One final check tomorrow before publish decision.
**Reinforce next:** Final pass tomorrow, then Polish translation decision.

---
## 2026-06-23 | Week 8 Day 2 | Score: N/A | Difficulty: N/A
**Covered:** Final read-through started. Identified a better placement for statistical testing: product grade check in Step 3, to back up the New vs Renewed price difference claim per brand. Read-through paused at price decay section — to continue tomorrow.
**Problems / gaps:** Read-through not completed. Statistical test for product grade section not yet added.
**Reinforce next:** Add normaltest → Kruskal → Dunn with Holm for product grade comparison in Step 3, then continue read-through from price decay section onwards.

---
## 2026-06-22 | Week 8 Day 1 | Score: N/A | Difficulty: N/A
**Covered:** Statistical validation section added after all-brands decay chart. Correct flow: normaltest (all brands fail normality, p=0.0000) → Kruskal-Wallis (p=1.8e-10, significant) → Dunn post-hoc with Holm correction (all three pairwise comparisons p < 0.001). Key concepts reinforced: H0/H1 framing for normaltest, Holm vs Bonferroni trade-off, large-sample caveat for significance testing.
**Problems / gaps:** Final read-through not done — deferred to tomorrow.
**Reinforce next:** Full top-to-bottom read-through of 08_final_project_sns.ipynb, decide if ready to publish.

---
## 2026-06-18 | Week 7 Day 4 | Score: N/A | Difficulty: N/A
**Covered:** Pandas practice completed: tier lambda extraction, idxmax/idxmin per brand (chained groupby pattern), aggregate-then-rank pattern for retention_rank. Key gotcha noted: groupby column order affects tuple output of idxmax — `['brand', 'tier']` needed for `.str[1]` to extract tier correctly. Notebook: USD decay section annotated, retention barplot consolidated to one instance, font sizes and chart code structure tidied. Sales section identified as needing annotations (Q4 spike, new iPhone launch effect, weak model callouts). Launch prices barplot highlights planned (Pixel 9 Pro Max outlier, flagship parity, 'a' series budget zone).
**Problems / gaps:** Sales chart annotations not yet added. Launch prices barplot highlights not yet added.
**Reinforce next:** Add sales annotations (Q4, launch effect, weak models) and launch price highlights. idxmax tuple order gotcha worth revisiting.

---
## 2026-06-17 | Week 7 Day 3 | Score: N/A | Difficulty: N/A
**Covered:** Price decay in % section cleaned up: tier decay charts simplified to 2-3 key tiers per brand, heatmaps added as a cleaner alternative (chart variety point from Kasia addressed). iPhone 13 chart reduced to Base vs Pro Max only. All-brands combined chart verified clean. Pandas practice started: T4 (idxmax/idxmin), T5 (scalar extraction), T6 (rank within groups) — all attempted, corrections given on idxmax multi-level gotcha and transform vs aggregate-then-rank distinction.
**Problems / gaps:** Pandas practice tasks not fully resolved — corrections given but not yet re-implemented by Adrian.
**Reinforce next:** Re-do T4-T6 with corrected patterns, then move on to Tasks 4-5 in notebook (retention barplot duplicate check, boxplot, sales section review).

---
## 2026-06-16 | Week 7 Day 2 | Score: N/A | Difficulty: N/A
**Covered:** Replaced unreadable per-generation decay line charts with per-brand product grade decay charts (Apple: Renewed vs Renewed Premium, Samsung/Google: New vs Renewed) and per-brand 1-year retention barplots. Adrian reviewed Tasks 1-2 fully and Task 3 partially — adjusted Samsung/Google grade observations, chart styling, retention bar colours/fonts. Identified price decay in % section as overcluttered vs the cleaner USD section. iPhone 13 submodels chart flagged for simplification (13 vs Pro only). Tier decay charts flagged for similar cleanup (fewer lines, e.g. Base vs Ultra vs Edge for Samsung).
**Problems / gaps:** Price decay in % section still overcluttered — needs same treatment as USD section (fewer tiers per chart, cleaner line selection). Tasks 4-5 not reached.
**Reinforce next:** Simplify price decay in % charts manually (Adrian's task). Add pandas groupby practice: extracting specific values from grouped data (e.g. tier with highest monthly decay).

---
## 2026-06-15 | Week 7 Day 1 | Score: N/A | Difficulty: N/A
**Covered:** Structural rework of project notebook following Kasia's review. New notebook `08_final_project_sns.ipynb` built via script: pipeline split into logical steps with inline markdown, "show the problem, show the solution" flow throughout, challenges surfaced as data is explored. Grade composition visualised and observed (not used as a filter) — kept all product grades after identifying that filtering to Renewed-only discards 90% of Samsung data. Per-brand grade comparison chart planned. Per-generation decay charts identified as unreadable (too many lines) — to be dropped or replaced tomorrow.
**Problems / gaps:** Product grade chart by generation (Apple) is unreadable — needs replacing with per-brand grade decay using `groupby(['brand', 'product_grade', 'days_rounded'])`. Per-generation line charts for Apple/Samsung/Google also too cluttered — replacement approach TBD.
**Reinforce next:** Build per-brand product grade decay charts (one per brand), decide what replaces per-generation charts (retention barplot per generation likely cleaner), continue with Polish translation plan.

---
## 2026-06-10 | Week 6 Day 3 | Score: N/A | Difficulty: N/A
**Covered:** Final audit of 07_final_project_adjusted_sns.ipynb — observations added for Samsung/Google base model charts, minor consistency fixes. Key findings section expanded: niche variant depreciation (Edge/Pro Fold), predecessor sales spike, 1–2yr buy-window value, iPhone 11 price convergence finding. Polish version created from scratch (07_final_project_pl.ipynb) using create script, then reviewed and manually polished by Adrian. Project considered complete and shared.
**Problems / gaps:** None — project wrapped.
**Reinforce next:** TBD after vacation.

---
## 2026-06-08 | Week 6 Day 1 | Score: N/A | Difficulty: 4/10
**Covered:** Polish and bug-fixing session on 07_final_project_adjusted_sns.ipynb. Fixed base_apple_df variable collision, corrected stale methodology note (sales data now correctly described as lower-bound indicator, not omitted), updated key findings with iPhone 13 secondary market king finding and Q4/Prime Day seasonality. Corrected Pro Max claim — data shows Base + Mini lead iPhone 13 sales, not Pro Max. Rejected tier retention barplot in favour of planned annotated shaded bands on tier decay charts.
**Problems / gaps:** Shaded band annotations on tier decay charts not yet implemented. Polish notebook (06_final_project_pl.ipynb) still not synced with all changes from Weeks 5–6.
**Reinforce next:** Implement axvspan shaded year bands on tier decay charts, then assess if project is ready to wrap or needs further polish.

---
## 2026-06-05 | Week 5 Day 5 | Score: N/A | Difficulty: 8/10
**Covered:** Major discovery: `monthly_sold` is Keepa's sales estimate buckets (50 = at least 50 units sold), not a sales rank — and existing `mean()` aggregation was methodologically wrong due to varying ASIN counts per submodel. Decision: keep `06_final_project_sns.ipynb` for price decay, rebuild sales section from scratch in `07_final_project_adjusted_sns.ipynb`. New pipeline: `resample('ME').last()` per ASIN + `sum()` across variants, aggregated to `month_year`. Built brand / brand+tier / submodel DataFrames, rebuilt all sales charts, wrote observations for iPhone 11/13/15 submodels. Sales section now has correct methodology and honest framing.
**Problems / gaps:** `base_apple_df` variable collision in pipeline (overwritten by sales version). Stale methodology note in cell-2 still references old incorrect framing. 1yr/2yr retention by tier not yet built. Key findings missing iPhone 13 Pro Max and seasonality bullets.
**Reinforce next:** Fix bug, update methodology note, add tier retention charts, update key findings. Session ran very long (~2+ hrs) due to unexpected methodological rebuild.

---
## 2026-06-03 | Week 5 Day 3 | Score: N/A | Difficulty: N/A
**Covered:** Tier decay charts built for all brands + per brand (Apple/Samsung/Google). Key finding: Apple Base outperforms Pro Max in long-term % retention; Samsung FE leads early; Google 'a' series is the strongest value holder. Base and flagship launch price charts over time. Pro Fold excluded from flagship chart with detailed analytical note. NEW column confirmed as USD. Full notebook reorder planned.
**Problems / gaps:** USD decay charts not yet built. Sales rank by tier not done. Debug cell still in notebook. Notebook order needs restructuring.
**Reinforce next:** Remove debug cell, reorder notebook per agreed structure, add USD decay charts, add sales rank by tier, update Polish notebook.

---
## 2026-06-02 | Week 5 Day 2 | Score: N/A | Difficulty: N/A
**Covered:** Annotation practice on 2 charts. All-brands decay chart: shaded first-year band, crossing-point annotations for all 3 brands. 1-year retention barplot: Pixel 5 anomaly annotated. Discussed line highlighting and circle annotations. Base vs flagship launch price scatter+line charts built. Pro Fold inclusion question raised.
**Problems / gaps:** Pro Fold decision deferred. Highlighting individual lines / circle annotations not yet implemented.
**Reinforce next:** Pro Fold decision, USD charts, tier aggregation for sales rank.

---
## 2026-06-01 | Week 5 Day 1 | Score: N/A | Difficulty: N/A
**Covered:** Launch price barplot added (sorted by value, brand colored) — iPhones not always most expensive, some Samsung models overlap. Identified that NEW column may be in cents not USD — needs verification before dollar charts. Decided to add USD price alongside % in existing aggregations rather than separate charts.
**Problems / gaps:** Tasks 2-3 (dollar decay charts) not done — price unit verification needed first. Polish notebook not updated yet.
**Reinforce next:** Verify NEW column units, add price_usd to existing aggregations, build dollar decay charts for all 3 brands, update Polish notebook.

---
## 2026-05-31 | Week 4 Day 7 | Score: N/A | Difficulty: N/A
**Covered:** Final polish on 06_final_project_sns.ipynb — Prime Day vlines added, iPhone 15 sales comparison added, all TODO placeholders filled with real observations, prose polished throughout. Polish version 06_final_project_pl.ipynb created with natural Polish prose. GitHub notebook rendering issue identified (nbconvert error) — PNG outputs confirmed present, likely GitHub-side transient issue. Planned next additions: $ price charts per submodel, launch price barplot year-over-year.
**Problems / gaps:** GitHub notebook rendering unreliable — not a file issue. build_final_notebook_sns.py lost (not committed). translate_to_polish.py not committed (file not found at commit time).
**Reinforce next:** $ price analysis (NEW / 100 per submodel), launch price barplot by year, README-based portfolio repo if GitHub rendering remains broken.

---
## 2026-05-30 | Week 4 Day 6 | Score: N/A | Difficulty: N/A
**Covered:** Created 05_final_project.ipynb — clean consolidated notebook with full pipeline cell, proper section flow, human-sounding prose, [TODO] placeholders for remaining observations. All charts included in logical order. build_final_notebook.py script created as reproducible generator. All DataFrames renamed systematically. vlines solved with invisible scatter traces for legend entries. Confirmed notebook runs without errors.
**Problems / gaps:** KPI board aesthetics still improvable. A few [TODO] placeholders remain for numeric values and observations. Plotly charts won't render statically on GitHub.
**Reinforce next:** Fill in [TODO] placeholders, polish KPI board, add any final observations. Project ready to share.

---
## 2026-05-29 | Week 4 Day 5 | Score: N/A | Difficulty: N/A
**Covered:** Axis labels added to all charts. Vline overlap on ms_chart_5/6 partially improved — decided to try facet_col by year and annotation box approaches tomorrow. pd_chart_1 split into Apple/Samsung/Google/combined versions. pd_chart_1b/1c reveal Samsung is New-only, Google is mixed. Combined brand decay chart added. pd_chart_8 (best time to buy barplot) identified as analytically weak — to be replaced with price distribution boxplot + KDE per brand. Pixel 5 outlier documented (Issue 15) — low launch price + early discontinuation = scarcity effect. Documented Issues 13-15 in case_study_issues.md.
**Problems / gaps:** vline overlap not fully solved. pd_chart_8 dropped as concept. KPI board still aesthetically poor.
**Reinforce next:** Final session — facet vline chart, boxplot + KDE for price distribution, KPI board polish, written conclusions scaffolded, notebook structure finalized.

---
## 2026-05-28 | Week 4 Day 4 | Score: N/A | Difficulty: N/A
**Covered:** Brand comparison at 1 year — iPhones retain value most, Pixel 5 outlier flagged as potentially sparse data. Best time to buy chart — steepest weekly price drop per generation (diff per ASIN, groupby generation+days_rounded, idxmin). KPI board with go.Indicator in 2×4 subplot grid — fixed add_trace row/col positioning, shortened titles with <br> splits. Learned go vs px distinction.
**Problems / gaps:** go.Indicator cluttering without row/col args — fixed. date_range tuple not accepted as value — used scalar (6 years) instead. Best time to buy chart has outliers (Pixel 10 far out) — boxplot per brand suggested as improvement.
**Reinforce next:** Final session tomorrow — polish charts, add written conclusions, consolidate into deliverable notebook. Consider boxplot for best-time-to-buy per brand.

---
## 2026-05-27 | Week 4 Day 3 | Score: N/A | Difficulty: N/A
**Covered:** Charts 3-6 built (monthly_sold by tier/generation, days_since_launch + real datetime). Resample+ffill applied to datetime charts to fix artifacts. Vlines working with pd.Timestamp * 1000 fix. monthly_sold data only starts late 2023 — limitation noted. Product grade split on Chart 1: Renewed vs Renewed Premium — Premium clearly more stable and expensive. No New iPhones on Amazon US confirmed. Planned next additions: brand comparison at 1-year lifecycle stage, best-time-to-buy inflection analysis, KPI board with go.Indicator cards.
**Problems / gaps:** monthly_sold coverage too short for meaningful seasonal analysis on real dates. vline annotation positioning needs refinement.
**Reinforce next:** Brand comparison bar chart at 365 days. Price inflection/best-time-to-buy. KPI board with Plotly go.Indicator.

---
## 2026-05-26 | Week 4 Day 2 | Score: N/A | Difficulty: 4-7/10
**Covered:** Pipeline cleanup (removed _x/_y duplicate columns). Created official_launch_prices.csv (63 submodels, real premiere dates, mean prices across storage tiers). Merged into pipeline — price_pct_of_launch now anchored to real launch prices, days_since_launch to real premiere dates. Charts 1 & 2 rebuilt — curves now start near 100%. ms_df aligned to same pipeline (official premiere dates, tier column). Documented Issues 10-12 in case_study_issues.md (Keepa premiere_date unreliable, storage price variation, unstable recent models).
**Problems / gaps:** iPhone 17 and other recent models spike above 150% — excluded from analysis, threshold ~10 weekly observations. Dataset not designed for this analysis — required significant external data sourcing to make it work.
**Reinforce next:** High-volume session. Charts 3-6 (monthly_sold). Product grade split (Renewed vs New vs Renewed Premium). Make charts interactive and polished. Push toward final deliverable.

---
## 2026-05-25 | Week 4 Day 1 | Score: N/A | Difficulty: 5/10
**Covered:** Created 04_interactive_charts.ipynb. Tier extraction implemented and verified (12 tiers: Base, Pro, Pro Max, Ultra, FE, Mini, Plus, +, a, Pro Fold, Edge, Pro XL). Charts 1 & 2 built. Discovered first_price was grouped by model not submodel — fixed to groupby('submodel_name'). Discovered tracking gap causes Pro/Pro Max to start mid-decay (iPhone 13 Pro gap = 212 days, Pro Max = 163 days). Documented as Issue 9 in case_study_issues.md. Chart plan saved to memory.
**Problems / gaps:** price_pct_of_launch normalization was wrong scope — fixed. Tracking gap cannot be filled, must be annotated/acknowledged.
**Reinforce next:** Annotate charts with actual first recorded day per submodel. Verify Charts 1 & 2 look correct after fix. Move to Charts 3-6 (monthly_sold).

---
## 2026-05-22 | Week 3 Day 5 | Score: N/A | Difficulty: 5/10
**Covered:** Updated case_study_issues.md with Issues 5-8 (probe ASIN gap, wrong dt.month column, agg('first') tracking gap problem, monthly_sold granularity). Apple price decay by generation chart built. Apple monthly_sold by submodel chart attempted — still cluttered. Designed full 6-chart interactive plan: tier-based filtering (submodel tier extracted from name by stripping generation_name prefix), per-generation submodel comparison, both relative (days_since_launch) and absolute (real datetime with event markers) views for price decay and sales rank.
**Problems / gaps:** Tasks 3 & 4 skipped — correctly identified as premature before chart approach was properly designed. monthly_sold still not clean enough for a final chart.
**Reinforce next:** Implement 6-chart plan. Start with tier extraction (`str.replace` + strip), verify with value_counts. Build Charts 1 & 2 (price decay) first, then 3-6 (monthly_sold). Event markers for BF/Christmas/launch on datetime charts.

---
## 2026-05-21 | Week 3 Day 4 | Score: N/A | Difficulty: 5/10
**Covered:** Launch price by submodel (Seaborn barplot, chronological order) — uptrend visible, likely inflation; Google launches cheaper than Apple. Price decay velocity in first 90 days — large apparent drops (40-60%) flagged as possibly artifact of tracking gap (first recorded price ≠ true launch price). monthly_sold per submodel chart built but unreadable — too many lines, needs filtering or small multiples.
**Problems / gaps:** `agg('first')` on NEW price not reliable as launch price proxy due to tracking gap. Task 3 visualization still not solved — brand aggregation too coarse, submodel too granular. Project alignment feeling loose.
**Reinforce next:** Fix monthly_sold chart: filter to one brand or top N models. Tighten project direction — each session should add one clear, defensible finding. Document tracking gap caveat in writeup.

---
## 2026-05-20 | Week 3 Day 3 | Score: N/A | Difficulty: 4/10
**Covered:** Written interpretation of seasonal chart (Oct/Nov Apple dip = new iPhone launch pressure + Black Friday; December reclaim across all brands). First look at monthly_sold_full.csv (18,489 rows; Apple 180 ASINs, Samsung 99, Google 83). Brand-level monthly_sold chart built but identified as misleading — aggregating across generations at different ages flattens signal into noise.
**Problems / gaps:** monthly_sold brand aggregation not meaningful — need per-generation view. Seasonal writeup unit phrasing needs tightening ("below 1.5%" should reference percentage points, not percent). Task 3 didn't yield useful insights in current form.
**Reinforce next:** Redesign monthly_sold chart: one line per generation_name, days_since_launch on x. Exploratory angle — extract more phenomena from limited columns (price decay shape, launch price comparison, rank velocity). Make the research "sexy" — don't assume, let data show.

---
## 2026-05-19 | Week 3 Day 2 | Score: N/A | Difficulty: 5/10
**Covered:** Rebuilt pipeline on full Postgres export (878k rows → 105k after resample, 893 ASINs). Exported all_asins_meta.csv. Renamed probe_asins_meta.csv. Recomputed price_pct_of_launch and regularized decay chart — chart described as "making much more sense." Re-ran seasonal analysis with correct groupby('asin').diff() scoping. Fixed dt.month bug (was extracting from listed_since instead of datetime). Final seasonal result: 36 rows, full 12-month coverage, Oct/Nov showing strongest negative diffs for Apple — consistent with new iPhone launch + Black Friday pressure.
**Problems / gaps:** dt.month extracted from wrong column (listed_since vs datetime) — caught and fixed same session. NEW * 100 workaround needed (export had new_price already divided, pipeline expected raw). backup_df = df without .copy() — same reference bug pattern.
**Reinforce next:** Correct interpretation of MoM price_diff values (units = percentage points, not dollars). Seasonal chart analysis and written interpretation. Keep drilling column scoping hygiene.

---
## 2026-05-18 | Week 3 Day 1 | Score: N/A | Difficulty: 5/10
**Covered:** Seasonal analysis design — MoM price diff (groupby asin + diff()) vs raw price_pct_of_launch. Adrian correctly identified age/season confound before being prompted. Seaborn lineplot syntax correct on first try. Identified .shift(1) scoping bug (crosses ASIN boundaries — same pattern as ffill scope). Seasonal result only 12 rows — data too sparse. Root cause confirmed: CSV export used 19 probe ASINs only, not full Postgres catalog (60 submodels, 19,565 price records). Full schema mapped (keepa.generations → submodels → products → price_history).
**Problems / gaps:** .shift(1) instead of groupby('asin').diff() — recurring scoping pattern. Seasonal analysis not completed due to data gap.
**Reinforce next:** Groupby scoping for any per-group operation (diff, ffill, transform). Tomorrow: discuss product_grade filter implications, export full dataset from Postgres, rebuild pipeline.

---
## 2026-05-15 | Week 2 Day 5 | Score: 9/10 | Difficulty: 5/10
**Covered:** pd.cut binning (50-day buckets), Seaborn barplot with hue by brand. Regularized x-axis by rounding days_since_launch to nearest 7 — eliminated Plotly shadow artifacts. Rebuilt clean brand decay chart. Added pd.cut and regularization patterns to pandas_concepts.md and important_info.md.
**Problems / gaps:** Seaborn order= passed unnecessarily (pd.cut Categorical handles it automatically). Q4 groupby syntax slightly off. Week 2 quiz coding tasks too close to session work — will recalibrate for Week 3.
**Reinforce next:** Complex groupby/agg syntax needs more reps. Week 3: seasonal analysis (Black Friday/Christmas WoW price effect), sales volume comparison if feasible.

---
## 2026-05-14 | Week 2 Day 4 | Score: 14/15 | Difficulty: 8/10
**Covered:** Brand-level aggregation: groupby(brand + days_since_launch) → mean price_pct_of_launch → one line per brand. Plotly brand decay chart with hline at 50%. Seaborn boxplot sorted by median per brand. Written analysis: Apple retains value best, decay shape, data quality concerns.
**Problems / gaps:** Multi-key groupby and Seaborn order pattern still unintuitive — required LLM assistance. px.line Series syntax causing visual artifacts (fixed to DataFrame syntax). Decay curve shape question answered descriptively, not analytically.
**Reinforce next:** Multi-key groupby and Seaborn order with more reps. Both patterns now in pandas_concepts.md.

---
## 2026-05-13 | Week 2 Day 3 | Score: 13/15 | Difficulty: 5/10
**Covered:** agg vs transform reinforced with targeted tasks. Brand comparison decay table. Normalized decay chart (price_pct_of_launch vs days_since_launch, color by brand). Key insight: one line per model is too cluttered — need brand-level aggregation for clean comparison (Day 4 task).
**Problems / gaps:** Task 4/5 used wrong df due to ambiguous task wording (Claude's fault — will specify df explicitly going forward). filtered_df overwritten immediately after creation.
**Reinforce next:** Brand-level aggregation: groupby(brand + days_since_launch) → mean price_pct_of_launch → one line per brand. Specify exact df in every task.

---
## 2026-05-12 | Week 2 Day 2 | Score: 14/15 | Difficulty: 5/10
**Covered:** Fixed pipeline bugs from Day 1 (resample without groupby, ffill syntax). Meta columns preserved via post-resample merge. days_since_launch recalculated after resample. Price decay curves for iPhone 13 and all iPhones (days_since_launch as x-axis). Decay summary table: first/last price, total_drop_pct, max_weekly_drop using diff().abs(). Added agg + diff patterns to pandas_concepts.md.
**Problems / gaps:** transform vs agg distinction still causing confusion under pressure. groupby().first() vs groupby().transform('first') mix-up.
**Reinforce next:** groupby agg vs transform — more reps. Keep cleaning up pipeline design (meta conversion once, not twice).

---
## 2026-05-11 | Week 2 Day 1 | Score: 2/4 (partial) | Difficulty: 7/10
**Covered:** Started 03_analysis.ipynb. Attempted full pipeline with meta preserved through resample. Pipeline ran but produced ~283 rows instead of ~3000 — two bugs identified: resample without groupby (collapsed all ASINs into one), and incorrect ffill syntax. Meta preservation through resample not solved.
**Problems / gaps:** `resample` without `groupby('asin')` prefix — critical mistake. ffill argument syntax wrong. Short session due to time constraints.
**Reinforce next:** Fix the two pipeline bugs. Solve meta column preservation through resample. Resume Parts 2 and 3.

---
## 2026-05-08 | Week 1 Day 5 | Score: 9.5/12 | Difficulty: 7/10 | Quiz: 7.5/9
**Covered:** Full clean pipeline from scratch (load → merge → days_since_launch → outlier removal → resample). Resampled multi-iPhone Plotly chart on cleaned data. Seaborn boxplot with sort by median. Brand comparison chart (Apple + Samsung S20 FE + S21). Week 1 quiz completed.
**Problems / gaps:** ffill missing after resample (holes in charts). Task 4 skipped — meta columns dropped before task required them (task ordering issue). `ignore_index` behavior reversed in quiz. `agg` vs `transform` distinction not fully articulated.
**Reinforce next:** Keep meta columns through pipeline from the start. ffill after resample. `agg` vs `transform` distinction. `ignore_index=True` behavior.

---
## 2026-05-07 | Week 1 Day 4 | Score: 13.5/15 | Difficulty: 5/10
**Covered:** Full resample pipeline from scratch (AMAZON column) — ffill scope correct this time. New notebook 02_cleaning.ipynb: days_since_launch column, negative days filter, outlier detection with groupby + transform + 3×median threshold (709 outliers removed). Multi-model Plotly line chart for all iPhones. Added groupby + transform to pandas_concepts.md.
**Problems / gaps:** `> 0` instead of `>= 0` in days filter (dropped 4 extra rows). No resample before final chart — plotted raw event data. Concept check question poorly worded by Claude ("no groupby" when "no merge" was meant).
**Reinforce next:** Resample before visualization. Precision in filter conditions (> vs >=).

---
## 2026-05-06 | Week 1 Day 3 | Score: 13.5/15 | Difficulty: 5/10
**Covered:** Reinforced resample pipeline (USED prices), merge on asin to add brand/model/listed_since to price DataFrame, first Plotly line chart (iPhone 13 weekly NEW prices). Confirmed downtrend in price over time visually.
**Problems / gaps:** ffill applied without groupby scope again (same mistake as Day 2 — needs more reps). set_index placement initially forgotten.
**Reinforce next:** ffill scope, set_index placement. Writing pandas_concepts entries independently.

---
## 2026-05-05 | Week 1 Day 2 | Score: N/A | Difficulty: 6/10
**Covered:** Data moved to `project1_phones_sales_analytics/data/` (gitignored). `data_schema_examples.md` created. `learning_materials/pandas_concepts.md` created with ToC + 5 concepts. Combined all 19 `_price_history.csv` files into one DataFrame (170k rows). Resampled NEW prices to weekly min per ASIN using `groupby + resample + reset_index + ffill`. Discussed event-based data structure, why ffill beats interpolation for price data, multi-index behavior after resample.
**Problems / gaps:** `resample` pattern non-obvious — especially multi-index output, `reset_index` placement, and `ffill` scope. Combining groupby + resample + ffill in one pipeline tripped Adrian up.
**Reinforce next:** Drill resample + reset_index + ffill pattern with coding tasks (not verbal Q&A). Design tasks.md with scoring. Concept checks as small code exercises.

---
## 2026-05-04 | Week 1 Day 1 | Score: N/A | Difficulty: 3/10
**Covered:** Repo structure setup (tasks/feedback/session_archive in root, CLAUDE.md updated). venv created in repo root with pandas/jupyterlab/seaborn/plotly. JupyterLab kernel configured in VS Code. Started 01_exploration.ipynb: loaded all_products_meta.csv, converted Keepa minute timestamps to datetime, computed tracking_gap_days (range -55 to +101 days, notable anomalies for newest models). Loaded iPhone 13 price_history, inspected event-based structure and non-null counts per price column — NEW dominates across all three brands.
**Problems / gaps:** Too much copy-paste from Claude — not enough active coding by Adrian. Scaffolding approach not applied yet.
**Reinforce next:** Scaffolded learning from Day 2: explain pattern → Adrian writes code → correct. Use English throughout.


## 2026-09-09 — ML Phase Week 3 Day 3 (Score: 78%, Difficulty: 5/10, 1h30)

**Focus:** Statistics on the pullback target — normaltest, Mann-Whitney U (EU vs RTH),
baselines, visualization. First real statistics session on the new pullback dataset
(m15_pullback_events.csv, 5278 `resumed` events).

**What went well:**
- Correctly read distribution shape (mean >> median, fat right tail) before testing normality
- Stated H0/H1 in plain terms before running tests, predicted the p=0.30 interpretation correctly
- EU (hour 3-4) / RTH (hour 10-11) window logic was actually correct — I initially flagged it
  as off-by-one and was wrong; verified on paper and retracted
- Found and independently fixed a real bug in Task 3: EU/RTH train/test baselines were sliced
  from the wrong (unfiltered) dataframe using the filtered dataframe's length, silently
  producing near-identical EU/RTH baselines despite genuinely different medians
- Good instinct in Task 4 questioning whether the "active hours" pattern was ET or local time

**What was wrong, found via a live experiment:**
- Used `.sample(200)` before normaltest/Mann-Whitney, reasoning that large samples always
  reject normality and that full data would show an even stronger (less trustworthy) gap.
  Verified together: full-data Mann-Whitney gives p≈2.56e-08 (rock solid); the same test
  across 5 random `.sample(200)` draws gave p ranging 0.0001–0.0090 — a 90x spread from
  which 200 points happened to get drawn. The predicted *direction* was right, but sample
  size should never be tuned toward an expected test outcome, and there was no
  computational reason to subsample (Mann-Whitney on 5,278 rows is instant). Fixed by
  rerunning on full groups — confirmed matching U statistic (81286.5).

**Reinforce next:** when subsampling is actually justified (compute cost, deliberate power
simulation) vs never justified (small dataset, no cost, "I expect a stronger result").
Consistent filtering through a full analysis chain (Task 3's bug pattern).

## 2026-09-10 — ML Phase Week 3 Day 4 (Score: pending, 60 min)

**Focus:** Kruskal-Wallis check on the hour-6-7/16-19 pattern from Day 3, first feature
table for the pullback-depth model, baseline re-check.

**What went well:**
- Kruskal-Wallis run and interpreted correctly (p=4.34e-28, reject H0) — the felt
  uncertainty was really about "what next" (post-hoc), a legitimate stopping point since
  no post-hoc test was assigned
- Reasoned soundly, independent of any bug, that after-hours/pre-market ATR spikes might
  reflect thin order books rather than real volume — trader-level skepticism, not just stats
- Reached a real methodological conclusion before seeing any model result: predicting exact
  depth_atr looks harder than direction prediction (already weak in past weeks), proposed
  modeling P(resumed) vs P(recrossed) at a given depth instead — mirrors the approach
  already shown to carry signal in regimatic-ml's insights_korekty.md (§4 stop tables).
  This is the new plan for tomorrow.
- Resolved the baseline confusion together: MAE≈1.0 ATR only means something next to Day 3's
  EU/RTH baselines (also ≈1.0) — a same-magnitude sanity check, not evidence of anything new

**Bug found:** `.agg(median_atr=('mean'))` — column named for median, function was actually
mean. The "hour 16 stands out" read was based on means pulled around by the known fat right
tail (max depth_atr≈22.9), not medians. Re-verified with the real median: the effect is
much less dramatic once outliers stop dominating.

**Acknowledged shortcut:** `prior_pullback_depth` used a plain `shift(1)` across the whole
table (no `block_id` existed yet) rather than tracking block boundaries — a deliberate,
stated tradeoff, not an oversight. Checked the actual damage: 4.3% of resumed rows would
get a prior-pullback value from an unrelated earlier trend; the two methods never disagreed
when both had a value (0%), so the cost was bounded to those specific rows, not systemic.

**Housekeeping (Claude, not scored):** added `block_id` to `03_pullback_target_m15.py`
(increments per directional block, not per reference point) and recomputed
`prior_pullback_depth` as `groupby('block_id').shift(1)` — closes the gap by construction.
`m15_pullback_events.csv` regenerated.

**Plan change:** next session moves from regression (exact depth_atr) to conditional
classification — P(resumed) vs P(recrossed) given depth reached, following regimatic-ml's
validated stop-survival table pattern.

**Reinforce next:** double-checking `.agg(name=('function'))` naming actually matches the
function used.

## 2026-09-11 — ML Phase Week 3 Day 5 (Score: solid, Difficulty: 4/10, 45 min)

**Focus:** Stop-survival table on XAUUSD M15 pullback data (mirroring regimatic-ml's §4
stop table), EU vs RTH stop sizing comparison. Short Friday wrap-up session.

**Results:**
- EU needs a 2.0 ATR stop for 80% survival; RTH needs only 1.5 ATR — directly confirms
  Wednesday's Mann-Whitney result (EU pullbacks run deeper) as a concrete, usable number
- Shape of the survival curve is broadly consistent with regimatic-ml's NDX numbers,
  though absolute magnitudes differ (expected — different instrument, established Monday)

**Good instinct, resolved together:** Adrian questioned whether excluding `recrossed`
events from the survival table "made sense" project-wide, since a stop that never sees the
trend resume is a real loss. Checked against `insights_korekty.md` directly: that table
also excludes `recrossed`, with an explicit caveat ("does not say how often you'd actually
profit"). Conclusion: two valid but different questions exist — "does the stop survive
*given* the trend resumes" (what both tables compute) vs "does the stop survive at all,
counting recrossed as an automatic loss" (a different, uncomputed question). Not a
contradiction — a matter of being precise about which one a number answers.

**Housekeeping:** Task 1's actual code/answer didn't make it into the saved file the first
time (pasted afterward) — verified numerically that the *unsaved* work matched the
resumed-only filter as specified, not a leakier unfiltered version.

**Adrian's feedback:** wants comprehensions/groupby/dict-building practiced more
regularly and from a scaffolded angle — flagged as a recurring friction point. Also noted
today's session skipped the warm-up drill, which he wants kept as a standing habit even on
short Friday sessions.

**Reinforce next:** dict/DataFrame-building comprehensions as a recurring warm-up topic.
Bring back the daily warm-up unconditionally, including short sessions.

---

## Week 3 summary

| Day | Focus | Outcome |
|---|---|---|
| Mon | Regime definition (EMA144/33 channel overlap) | Fixed 2 real flicker bugs found via candle-level inspection |
| Tue | Adrian's independent hands-on validation | Confirmed regime blocks behave sensibly at scale |
| Wed | Pullback-depth target + stats (normaltest, Mann-Whitney) | EU pullbacks statistically deeper than RTH (p=2.56e-08); baseline MAE≈1.0 ATR |
| Thu | Kruskal-Wallis on hour pattern, feature table, block_id fix | Hour effect confirmed but overstated by a mean/median mixup bug; pivoted plan from regression to conditional classification |
| Fri | Stop-survival table (EU vs RTH) | EU needs 2.0 ATR stop, RTH 1.5 ATR for 80% survival — first directly actionable number of the project |

**What changed mid-week:** originally aimed at predicting exact `depth_atr` via regression;
Adrian correctly judged this too hard (matching the project's own experience with direction
prediction in earlier weeks) and proposed conditional classification instead — P(resumed)
vs P(recrossed) given depth reached — which Friday's stop table now supports empirically.

**Recurring theme:** every "surprising" result this week was checked on actual candle-level
numbers before being trusted (Monday's flicker, Wednesday's sampling risk, Thursday's
mean/median bug) — this habit caught three real bugs that would otherwise have shipped
silently correct-looking output.

## 2026-09-13 — Week 3 Weekend Quiz (Score: ~80%, 17 min)

**Format:** 5 parts - regime definition, pullback target, statistics, baselines/stop table,
judgement. No notes.

**Strong:** B2, B3, B4, C1, C2, C3, C4, D1, D2, D3, E1 all correct and precise - real
mechanism understanding, not just definitions repeated back. B4 in particular captured
that even a micro-pullback (same-candle resolution) skews the median if it's not
realistically tradeable given costs.

**Weak:**
- A2: admitted guessing rather than recalling the actual July 2nd flicker bug and its
  channel-overlap fix
- A3: too terse/imprecise on why price *inside* the EMA144 channel needed a fix (the "gap
  between rules" framing, not just "one EMA vs two")
- E2: misread the question - answered about the resumed-only methodology choice (a
  deliberate, documented decision, re-litigated Friday) rather than a genuinely silent bug
  (e.g. Monday's flicker or Thursday's mean/median .agg naming mismatch)
- C5 answered correctly (False) but explicitly asked for the reasoning to be restated -
  provided: sample size should never be tuned toward an expected test outcome; empirically,
  5 different .sample(200) draws gave p ranging 0.0001-0.0090 vs a stable p=2.56e-08 on the
  full 5278 rows

**Adrian's feedback on quiz format:** found the "what happened this week" recall-style
questions (A2, A3, B1, E1) frustrating - felt like trivia rather than testing useful
understanding. Discussed: the intent was testing whether a real bug/decision could be
reconstructed from memory (transfer to future situations), not the fact itself - but this
didn't land well as a format. **Plan for next quiz: fewer "what happened" questions, more
"would this work in a new/hypothetical situation" questions** - tests transfer without the
recall-trivia feel.
