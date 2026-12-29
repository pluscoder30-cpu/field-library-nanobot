import json
import cupyfield as cp
a = cp.array([[1.0, 2.0], [3.0, 4.0]])
b = cp.array([[5.0, 6.0], [7.0, 8.0]])
out = [{"mm": a.matmul(b).to_list(), "t": a.transpose().to_list(),
        "sum": a.sum(), "mean": b.mean(), "max": b.max()}]
print(json.dumps(out, sort_keys=True))
