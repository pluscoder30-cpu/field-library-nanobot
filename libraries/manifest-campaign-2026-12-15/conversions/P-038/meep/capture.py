import json
import meepfield as mp
g = mp.Grid1D(n=120)
ez = g.run(120)
out = {"max": round(g.max_field(), 9), "energy": round(g.field_energy(), 9),
       "probe": [round(ez[i], 9) for i in (20, 40, 60, 80, 100)]}
print(json.dumps(out, sort_keys=True))
