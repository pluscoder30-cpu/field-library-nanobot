import json, sfepyfield as m
x, u = m.solve_poisson_1d(8)
out = {"x": x, "u": u, "norm": m.l2_norm(u, 8)}
print(json.dumps(out, sort_keys=True))
