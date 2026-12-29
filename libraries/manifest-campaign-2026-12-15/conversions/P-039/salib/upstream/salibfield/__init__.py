"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
import math
_PHI = (1.0 + math.sqrt(5.0)) / 2.0
def sample(problem, N):
    X = []
    for i in range(N):
        row = []
        for j in range(problem["num_vars"]):
            u = ((i + 1) * (_PHI ** (j + 1))) % 1.0
            lo, hi = problem["bounds"][j]; row.append(lo + u * (hi - lo))
        X.append(row)
    return X
def correlate(X, Y):
    n = len(Y); my = math.fsum(Y) / n; out = []
    for j in range(len(X[0])):
        col = [row[j] for row in X]; mx = math.fsum(col) / n
        cov = math.fsum((col[i] - mx) * (Y[i] - my) for i in range(n))
        vx = math.fsum((v - mx) ** 2 for v in col); vy = math.fsum((v - my) ** 2 for v in Y)
        out.append(cov / math.sqrt(vx * vy) if vx > 0 and vy > 0 else 0.0)
    return out
