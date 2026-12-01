# Weekend Quiz - Week 14

No notes, no running code. 2-4 sentences per answer is enough.

---

**Q1.** `mlflow.sklearn.log_model(model, name='xauusd_range_multiplier')` - does this create a new
version of the registered model `xauusd_range_multiplier`? What does `name` mean here, and which
call actually creates a version?


It does not - it creates a new model under that name.
Version is created automatically if you log a given model, depending on previous versions of a given model, e.g. if v1 is there, the next one will be v2.
You create a model by using register_model().





**Q2.** You wrote `register_model(f'runs/{run_id}/model', NAME)` (no colon). It didn't crash. What
happened, and how would you notice in the UI?


It would register a model with run_id under that given Name.
I'd see it under Models in Mlflow UI.



**Q3.** The whole registered model got deleted in the UI, champion included. The production run
still exists. List the steps to bring the champion back. Why is it possible at all?

1. Simply fetch the run id from the MLflow UI and register it under a given name + set the alias. It's possible as the run id is still there, we just deleted the logged model/versions.




**Q4.** Champion MAE 0.3020, challenger MAE 0.3016, both on the same 281 fair rows, period-to-period
noise about 0.023. What does `should_promote(..., margin=0.02)` return, and why is that the right
answer?

False, as the difference is below the margin.



**Q5.** Why does `retrain.py` log a run even when the challenger loses?


Because it's supposed to do so and it makes sense for me to see how it works, and whether it worked. The run could fail for whatever reason, and we should be aware of that + also have a possibility to detect bugs.


**Q6.** `log_metrics({'test_mae': 0.30, 'first_date': '2025-06-17'})` crashes. Why, and where does
`first_date` belong instead?

I don't remember - this is a retarded question. I remember there was an issue with the date due to time format, it could go into log_params instead, but it's a bs question.



**Q7.** `def get_history(symbol, start, end=dt.date.today())` - the function runs inside a server
that has been up since Monday. On Thursday you call `get_history('XAU/USD', '2026-11-20')`.
Which `end` does it use, and what's the fix?

You could simply set a start accomodated to the dates you want to get. My function had a fixed get_history where it fetched all dates including today properly.



**Q8.** You compare two data feeds and the 8:15-9:00 power differs by about 0.2 in log terms. Is
that "small"? What do you compare it against to decide?


That DEPENDS - the magnitude could be big or small, depending on the acutal results - you can take the means, or better use describe() and see the magnitude of data to call that. 