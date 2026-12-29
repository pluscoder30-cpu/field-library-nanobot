import json, salibfield as m
P = {"num_vars": 2, "names": ["a", "b"], "bounds": [[0.0, 1.0], [0.0, 10.0]]}
X = m.sample(P, 6); Y = [r[0] + 2.0 * r[1] for r in X]
out = {"X": X, "S": m.correlate(X, Y)}
print(json.dumps(out, sort_keys=True))
