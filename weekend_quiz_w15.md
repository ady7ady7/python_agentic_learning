# Weekly Quiz - Week 15

No notes, no running code. 2-4 sentences per answer is enough. 5 points each.

---

**Q1.** You need, on every M1 bar, that day's mean bar range. Version B: `groupby().agg()` then
`merge` back. Version C: `groupby().transform('mean')`. Which is faster, and name one thing that
can go wrong in B that cannot happen in C.

B changes the number of rows at first, so then it requires a merge -> this could cause duplicated rows, which won't ever happen in C. 

For that reason, C is a tiny bit faster (not much), and it doesn't change the number of rows, we just need one line to do everything.



**Q2.** `merge(daily, on='trade_date')` returns more rows than the left table had. What happened,
and which argument makes pandas stop with an error instead?

There were duplicate rows and they were merged, we should use validate argument for that "m:1".



**Q3.** `def fetch(end=dt.date.today()):` inside a server started on Monday. What `end` does a call
on Thursday use, and how do you fix it?


It would still use the Monday as end - we shouldn't use today() as a default argument, as it will be saved/executed on the basis of the moment the fcuntion started. Instead we should put that dt.date.today() inside the function to check it with each call properly.



**Q4.** The CSV has UTC timestamps. What is the difference between `tz_localize('UTC')` and
`tz_convert('America/New_York')`, and why can't you just subtract 5 hours instead?


Subtracting doesn't make sense for the DST reason - even in one timezone, the subtracting would leave 1 hr difference depending on the DST.

Tz_convert remains the underlying timezone as the same, yet it converts current timezone to a different one.
Localize changes the timezone completely.


**Q5.** Name two reasons to store bronze as Parquet rather than CSV. One must be something that
breaks if you use CSV.

- CSV is a text-type file, it stores all data as text, including dates, numbers etc. In other words, we lose data types when we use it; Parquet keeps the data types.
- CSV takes about 100% more space, simple as that.


**Q6.** What is reconciliation in a data pipeline, and why is
`assert len(silver) == valid_days` (where `valid_days = len(silver)`) useless as a check?

Because one is based directly on the other XD, so it doesn't make any sense.


**Q7.** Why does silver keep the early-close days instead of dropping them? Give one concrete
feature that would be silently wrong if silver dropped them.


Calculating any means etc. ema33 would be heavily skewed if we deleted early-close days.


**Q8.** You find that NQ touches the prior day's high on 70% of days when it opens within 0.2 ATR
of it. Why does that not show the level "attracts" price, and what would you compare 70% with?

No, it can be simply a matter of standard volatility function; random noise. In order to check whether that level really attracts the price, we should compare the % of touches of the opposite point, and compare the touch of 0.2 ATR at any random time to also check. There's a high chance it's a matter of standard noise/volatility.
