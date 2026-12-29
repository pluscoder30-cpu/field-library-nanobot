
import json, polarsfield as m
f = m.Frame({"g": [1.0, 1.0, 2.0, 2.0], "x": [1.0, 2.0, 3.0, 4.0], "y": [10.0, 20.0, 30.0, 40.0]})
out = {"height": f.height, "width": f.width, "sum_x": f.sum("x"), "mean_x": f.mean("x"),
       "group_mean": {str(k): v for k, v in f.group_mean("g", "y").items()},
       "filtered": f.filter([True, False, True, False]).column("x"),
       "sorted": f.sort_by("y", descending=True).column("y"), "rows": f.head(2).to_rows()}
print(json.dumps(out, sort_keys=True))
