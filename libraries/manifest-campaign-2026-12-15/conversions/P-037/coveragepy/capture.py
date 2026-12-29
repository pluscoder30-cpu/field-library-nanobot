SRC = "def f(x):\n    if x > 0:\n        return 1\n    return -1\n"
import json
import coveragefield as cv
r = cv.measure(SRC, [("f", (3,)), ("f", (-2,)), ("f", (7,))])
out = [{"hits": {str(k): v for k, v in r["hits"].items()}, "covered": r["covered"],
        "missing": r["missing"], "total": r["total"], "percent": round(r["percent"], 9),
        "arcs": [list(a) for a in r["arcs"]]}]
print(json.dumps(out, sort_keys=True))
