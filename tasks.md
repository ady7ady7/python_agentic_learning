# Week 17 Day 4 (continued W17D5) - drills on real data, then the first session-level table

~70 min. Block 0 is more drills (same patterns, check values). Block 1 builds a table with
**one row per session** - the base for the funnel, cohorts and the purchase-propensity model
later. Block 2 is one chart and two comments.

New today, only two things: **duration from two timestamps**, and **capping a value** with
`F.least`. Everything else is repetition.

Rubric (total 100):

| Block | Points | What counts as a substantive error |
|---|---|---|
| 0. Drills | 30 (6 per drill) | result differs from the check value |
| 1. Sessions table | 40 | wrong grain (not one row per session), checks don't match |
| 2. Chart + comments | 30 | a conclusion the chart doesn't show |

Notebook setup (first cell, **before** the session):

```python
import os, sys
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

from pyspark.sql import SparkSession, functions as F
spark = (SparkSession.builder.appName('clickstream').master('local[*]')
         .config('spark.driver.memory', '8g')
         .config('spark.sql.session.timeZone', 'UTC')
         .getOrCreate())

bronze = spark.read.parquet('project5_ecommerce_clickstream/data/bronze/events')
oct_df = bronze.filter(F.col('month') == '2019-10')
```

Pattern card from Tuesday (P1 one number, P2 filter + one number, P3 count per group, P4 agg per
group, P5 `F.sum(F.when(...))`, P6 rate) - it's still at the top of last session's cell in
`practice.ipynb`.

---

## Block 0 - Drills on October (~20 min) - 30 pts

- D1. Number of **distinct users who bought anything** (filter first, then one number).
  Check: 347 118.
- D2. Average `price` per `event_type`. Check: purchase 309.56, view 288.98, cart 333.83.
- D3. Top 3 `category_code` by number of **purchase** events. Check: electronics.smartphone
  338 018, then null 173 425, then electronics.audio.headphone 30 503.
- D4. Users with the most sessions: per `user_id`, `F.count_distinct('user_session')`, top 3.
  Check: user 512475445 with 7 400 sessions. Comment: is that a person? (7 400 sessions in 31
  days = ~240 a day.) What should silver do with users like that?
- D5. Conversion of electronics vs everything else. A flag column:
  `F.col('category_code').startswith('electronics')`, then P6 grouped by the flag.
  You'll get **three** rows: true, false and null - `category_code` is null for 32% of rows and
  anything done to a null gives null. Check: true -> about 0.0281.

- [x] D1-D5 (done W17D4, 28/30 - D4 comment missing)

---

## Block 1 - Sessions table (~30 min) - 40 pts

### Concept 1 - duration from two timestamps
`F.unix_timestamp(col)` turns a timestamp into **seconds since 1970** (one big integer).
The difference of two of them is the number of seconds between them:
```python
toy = spark.createDataFrame([('s1', '2019-10-01 10:00:00'), ('s1', '2019-10-01 10:02:30')],
                            ['session', 't']).withColumn('t', F.to_timestamp('t'))
(toy.groupBy('session')
    .agg(F.min('t').alias('start'), F.max('t').alias('end'))
    .withColumn('duration_sec', F.unix_timestamp('end') - F.unix_timestamp('start'))
    .show())          # duration_sec = 150
```

### Task
One row per session from `oct_df`. First drop the 2 rows with no session:
`oct_df.filter(F.col('user_session').isNotNull())`. Then `groupBy('user_session')` and in **one**
`agg`:

| column | how | what it means |
|---|---|---|
| `user_id` | `F.first('user_id')` | the session's user (one per session) |
| `n_events` | `F.count('*')` | all events |
| `n_views` | `F.sum(F.when(view, 1).otherwise(0))` | product views |
| `n_carts` | same with cart | add-to-cart events |
| `has_purchase` | `F.max(F.when(purchase, 1).otherwise(0))` | 1 if the session bought anything |
| `n_products` | `F.count_distinct('product_id')` | how many different products |
| `start`, `end` | `F.min` / `F.max` of `event_time` | first and last event |

After the `agg`: `duration_sec` as in the concept.

Write it: `.write.mode('overwrite').parquet('project5_ecommerce_clickstream/data/gold/sessions_oct')`.
Then read it back and check (one `select` with all four recipes, P1 style):
- number of rows: 9 244 421 (= distinct sessions you counted on W16D3)
- average `has_purchase`: about 0.0681 (yesterday's per-session share, on real data)
- average `n_views`: about 4.41
- average `duration_sec`: about 1 042 s, and the median:
  `F.expr('percentile_approx(duration_sec, 0.5)')` - about 63 s

Comment: mean 1 042 s (17 min) vs median 63 s (1 min). Why so far apart, and which one tells
you what a "typical" session looks like?

- [ ] sessions table written and read back
- [ ] 4 checks match
- [ ] mean vs median comment

---

## Block 2 - Does browsing more lead to buying? (~20 min) - 30 pts

### Concept 2 - capping with `F.least`
Some sessions have hundreds of views. To keep the chart readable, put everything from 20 up into
one bar: `F.least(F.col('n_views'), F.lit(20))` takes the smaller of the two -> 1, 2, ..., 19, 20.
(`F.lit(20)` = the constant 20 as a column.)

### Task
1. On the sessions table: `withColumn('views_capped', F.least(...))`, then per `views_capped`:
   number of sessions (`F.count('*')`) and purchase rate (`F.avg('has_purchase')`).
   Order by `views_capped`, `toPandas()`. Check: 21 rows (0 to 20); 1 view -> about 0.031,
   2 views -> about 0.088.
2. Seaborn bar chart: `x='views_capped'`, `y='rate'`, a title saying what it shows.
3. Comments, 1-2 sentences each:
   - What happens between 1 and 2 views, and after that?
   - There are 1 768 sessions with **0** views and a purchase rate of ~0.53. Which earlier
     finding does that remind you of? (W16D3.)
   - Does this chart show that more browsing **causes** buying? (Think: who opens one product
     and leaves, and who opens three?)

- [ ] chart
- [ ] three comments

---

End of session: difficulty 1-10, time.
