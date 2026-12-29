import json
import optunafield as op
s = op.Study(seed=11)
for x, v in ((0.1, 3.0), (0.2, 1.5), (0.3, 2.0), (0.4, 0.75)):
    s.enqueue({"x": x}, v)
out = {"best": s.best_value, "best_x": s.best_trial.params["x"],
       "prune_hi": op.median_prune([1.0, 2.0, 3.0], 2.5),
       "n": len(s.trials)}
print(json.dumps(out, sort_keys=True))
