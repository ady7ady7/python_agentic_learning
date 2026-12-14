# Weekly quiz W16 - Spark basics, session flags, partitions, checks

Answer from memory, **without running code**. Write your answer under each question.
"Don't know" is a fine answer - it tells me what to repeat next week.
8 questions x 5 points = 40.

Context for all questions: a Spark DataFrame `df` of shop events with columns
`event_time, event_type ('view' / 'cart' / 'purchase'), brand, price, user_id, user_session`.

---

## Q1. Recipe vs result (5)

```python
n = F.count_distinct('user_id')
print(n)
```
a) What does `print(n)` show - a number or something else? Why?
b) Write the line(s) that give the number of distinct users as a plain Python int.

**Answer:**

a) If I'm not mistaken, it should be F.col('user_id'), as currently it won't work properly. It is designed to write the number of unique user_ids 

b) n = F.count_distinct(F.col('user_id')).cast('int)
print(n)

---

## Q2. What's wrong with this aggregation? (5)

```python
per_brand = df.groupBy('brand').agg(
    F.sum(F.when(F.col('event_type') == 'view', 1)).alias('views'),
    F.sum(F.when(F.col('event_type') == 'purchase', 1)).alias('purchases'),
    (F.col('purchases') / F.col('views')).alias('conversion'),
)
```
a) Why does it fail?
b) Rewrite it so it works (the rule in one sentence + the code).

**Answer:**

a) We're creating new cols -> views + purchases, and we shouldn't aggregate them at that point

b) per_brand = df.groupBy('brand').agg(
    F.sum(F.when(F.col('event_type') == 'view', 1)).alias('views'),
    F.sum(F.when(F.col('event_type') == 'purchase', 1)).alias('purchases'),
)

per_brand = per_brand.withColumn('conversion', F.col('purchases') / F.col('views'))

---

## Q3. Session flags - fill in the table (5)

```python
flags = df.groupBy('user_session').agg(
    F.max(F.when(F.col('event_type') == 'cart', 1)).alias('has_cart'),
    F.max(F.when(F.col('event_type') == 'purchase', 1)).alias('has_purchase'),
)
```
Input rows:

| user_session | event_type |
|---|---|
| s1 | view |
| s1 | cart |
| s2 | view |
| s2 | view |
| s3 | view |
| s3 | purchase |

Fill in the result:

| user_session | has_cart | has_purchase |
|---|---|---|
| s1 | 1 | 0 |
| s2 | 0 | 0 |
| s3 |  0 | 1 |

Which session is the "puzzle" type we found in October data, and what did it tell us about the
cart events?

**Answer:**

s3 - NOT EVERY purchase event has a cart.


---

## Q4. `max` vs `sum` over `F.when` (5)

a) What does `F.when(F.col('event_type') == 'cart', 1)` give on a row where `event_type` is `'view'`?
b) Over one session with 3 cart events: what does `F.max(...)` of that give, and what does `F.sum(...)` give?
c) Which one answers "did it happen?" and which "how many times?"

**Answer:**

a) 0
b) F.max( ) gives 1 as the "max" value, F.sum gives the sum = 3.
c) F.max() asnwers if it happened, F.sum answers how many times.
---

## Q5. Partitions and overwrite (5)

Table path `events/`, written with `.write.mode('overwrite').partitionBy('month').parquet('events/')`.
Run in this order: write October, then write November, then write October again.

a) Which `month=...` folders exist at the end **with** `partitionOverwriteMode=dynamic`?
b) And **without** it (default setting)?
c) One sentence: why does that matter for a monthly pipeline?

**Answer:**

I don't remember, I don't understand that topic well.


---

## Q6. Idempotency (5)

a) Define idempotency in one sentence, in your own words.
b) Someone changes `bronze.py` to `.write.mode('append')`. You run October twice.
   What happens to the October row count, and why is it a problem for everything built on bronze?

**Answer:**
a) Any data that is already there is not duplicated, we only append new data.
b) It gets duplicated as append normally adds data at the end of what we have.

---

## Q7. A check that can fail (5)

Two versions of a check in `bronze.py`:

```python
# A
bronze_df = to_bronze(raw_df)
assert bronze_df.count() == bronze_df.count()

# B
n_src = raw_df.count()
n_back = spark.read.parquet(BRONZE_PATH).filter(F.col('month') == month).count()
assert n_src == n_back
```
Which one is useful and why? Name one real problem that B would catch and A wouldn't.

**Answer:**

a) useless, we basically check data on itself.
b) B is alright, it checks our aggregated data vs independently loaded data, two different data sources basically - it could catch some duplicate rows or other issues.


---

## Q8. Average of rates vs overall rate (5)

| brand | views | purchases |
|---|---|---|
| A | 10 | 5 |
| B | 1000 | 10 |

a) Conversion (purchases / views) of each brand.
b) The average of those two conversions.
c) The conversion of the whole shop (both brands together).
d) Which of b) / c) describes the shop, and why are they so different?


a) A = 0.5 - 50%; B = 0.01 - 1%
b) It depends if its weighted or not XD, normally it's 25.5%, weighted it's different.
c) 0.0148~ - 1.5%
d) It depends on what we actually want to know and analyze. B is kinda useless, as it averages data that shouldn't be averaged for real - this data is not  connected to each other really.

A is useful, because we have a specified look on a particular product - we could always base our campaign and profits on our strongest products. 

C is also useful, as it shows the total conversion and allows us to look more strategically on our shop as a whole and perhaps try to find proper balance between products.

**Answer:**

---

## Grading - 23/40

| Q | Pts | Note |
|---|---|---|
| 1 | 0/5 | `print(n)` shows a Column (a recipe), not a number - `'user_id'` as a string works fine. `.cast` is another recipe, it computes nothing. Number: `df.select(F.count_distinct('user_id').alias('n')).first()['n']` |
| 2 | 4/5 | Code correct. Rule more precisely: inside `agg` only columns that existed before `groupBy` exist; `views` / `purchases` are created by this `agg`, so they can be used only after it |
| 3 | 4/5 | Logic right, but `F.when` without `.otherwise` gives **null**, not 0 - so s2 is null/null. s3 is the puzzle: a purchase with no cart event -> cart events are logged incompletely, the cart step of the funnel can't be trusted |
| 4 | 3/5 | a) null, not 0 (same as Q3). b), c) correct |
| 5 | 0/5 | Honest "don't know" - goes into repetition. With dynamic: 2019-10 and 2019-11 (each write replaces only its own month). Without: only 2019-10 (default overwrite deletes the whole table, then writes October). Matters because a monthly rerun must not wipe the other months |
| 6 | 3/5 | a) Idempotency = running the same job with the same input any number of times gives the same result. "Only append new data" is incremental loading, a different idea. b) Correct: October doubled. Missing why it hurts: every count, conversion and model built on bronze is silently doubled for that month |
| 7 | 5/5 | Correct. B also catches lost rows (e.g. rows that went into another partition folder) |
| 8 | 4/5 | a) b) c) correct (50%, 1%, mean 25.5%, shop 15/1010 = 1.49%). d) c) describes the shop; b) gives brand A (10 views) the same weight as brand B (1000 views). Note: the average weighted by views **is** c) |

**Repeat next week:** recipe -> select -> action (Q1, 2nd time this week); `F.when` gives null
when the condition fails; partitions + dynamic overwrite; idempotency definition.
