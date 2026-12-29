
import json, pysphfield as m
out = {"k0": m.kernel(0.0, 1.0), "k05": m.kernel(0.5, 1.0), "k1": m.kernel(1.0, 1.0), "k2": m.kernel(2.0, 1.0),
       "density": m.density([(0.0, 0.0, 0.0), (0.5, 0.0, 0.0)], [1.0, 2.0], 1.0),
       "pressure": m.pressure(1002.0, 1000.0, 10.0),
       "step": m.euler_step([(0.0, 0.0, 0.0)], [(1.0, 0.0, 0.0)], [(0.0, -2.0, 0.0)], 0.5)}
print(json.dumps(out, sort_keys=True))
