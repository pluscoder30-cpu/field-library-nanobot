IMG = [[0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
       [0.0, 9.0, 9.0, 0.0, 8.0, 0.0],
       [0.0, 9.0, 9.0, 0.0, 8.0, 0.0],
       [0.0, 0.0, 0.0, 0.0, 8.0, 0.0],
       [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]
import json
import cellposefield as cp
labels, regions = cp.segment(IMG, 5.0)
out = [{"labels": labels,
        "regions": [{"label": r["label"], "area": r["area"],
                     "centroid": [round(v, 9) for v in r["centroid"]],
                     "diameter": round(r["diameter"], 9)} for r in regions]}]
print(json.dumps(out, sort_keys=True))
