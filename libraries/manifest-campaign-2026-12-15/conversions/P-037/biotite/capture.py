import json
import biotitefield as bt
s = bt.Sequence("ACGTACGTGGCC")
a = bt.AtomArray([(0.0, 0.0, 0.0), (3.0, 4.0, 0.0), (3.0, 4.0, 12.0)], ["C", "C", "O"])
out = [{"gc": round(s.gc_content(), 9), "centroid": [round(v, 9) for v in a.centroid()],
        "d01": round(a.distance(0, 1), 9), "rg": round(a.radius_of_gyration(), 9),
        "bonds": a.bonds(13.0)}]
print(json.dumps(out, sort_keys=True))
