import json
import daskfield as dk
G = {"x": 2.0, "y": 3.0, "s": ("add", "x", "y"), "p": ("mul", "s", "x"), "n": ("neg", "p")}
out = [{"order": dk.order(G), "vals": list(dk.compute(G, "s", "p", "n")),
        "parts": dk.partitioned_sum([1.0, 2.0, 3.0, 4.0, 5.0, 6.0], 3)}]
print(json.dumps(out, sort_keys=True))
