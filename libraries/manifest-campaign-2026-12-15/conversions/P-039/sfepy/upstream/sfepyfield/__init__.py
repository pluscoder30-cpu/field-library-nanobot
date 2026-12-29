"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
import math
def mesh_1d(n): return [i / n for i in range(n + 1)]
def solve_poisson_1d(n, source=1.0):
    h = 1.0 / n; N = n - 1
    if N <= 0: return mesh_1d(n), [0.0] * (n + 1)
    a = [0.0] * N; b = [2.0 / h] * N; c = [0.0] * N; d = [source * h] * N
    for i in range(N):
        if i > 0: a[i] = -1.0 / h
        if i < N - 1: c[i] = -1.0 / h
    for i in range(1, N):
        w = a[i] / b[i-1]; b[i] -= w * c[i-1]; d[i] -= w * d[i-1]
    u = [0.0] * N; u[N-1] = d[N-1] / b[N-1]
    for i in range(N - 2, -1, -1): u[i] = (d[i] - c[i] * u[i+1]) / b[i]
    return mesh_1d(n), [0.0] + u + [0.0]
def l2_norm(u, n):
    h = 1.0 / n; return math.sqrt(h * math.fsum(v * v for v in u))
