"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
import math

def _solve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col])); M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for r in range(n):
            if r != col and M[r][col] != 0.0:
                f = M[r][col] / pv
                for c in range(col, n + 1): M[r][c] -= f * M[col][c]
    return [M[i][n] / M[i][i] for i in range(n)]

class LinearRegression:
    def fit(self, X, y):
        Xb = [[1.0] + list(r) for r in X]; n = len(Xb[0])
        A = [[math.fsum(Xb[k][i] * Xb[k][j] for k in range(len(Xb))) for j in range(n)] for i in range(n)]
        b = [math.fsum(Xb[k][i] * y[k] for k in range(len(Xb))) for i in range(n)]
        w = _solve(A, b); self.intercept_ = w[0]; self.coef_ = w[1:]; return self
    def predict(self, X): return [self.intercept_ + math.fsum(c * v for c, v in zip(self.coef_, r)) for r in X]
def r2_score(y, p):
    my = math.fsum(y) / len(y); ssr = math.fsum((a - b) ** 2 for a, b in zip(y, p)); sst = math.fsum((a - my) ** 2 for a in y)
    return 1.0 - ssr / sst if sst > 0 else 0.0
def accuracy_score(a, b): return sum(1 for x, y in zip(a, b) if x == y) / len(a)
class KMeans:
    def __init__(self, n_clusters, max_iter=100): self.n_clusters = n_clusters; self.max_iter = max_iter
    def fit(self, X):
        C = [list(X[i]) for i in range(self.n_clusters)]
        for _ in range(self.max_iter):
            labels = [min(range(self.n_clusters), key=lambda k: math.fsum((v - C[k][j]) ** 2 for j, v in enumerate(r))) for r in X]
            new = []
            for k in range(self.n_clusters):
                pts = [r for r, l in zip(X, labels) if l == k]
                new.append([math.fsum(p[j] for p in pts) / len(pts) for j in range(len(X[0]))] if pts else C[k])
            if new == C: break
            C = new
        self.cluster_centers_ = C; self.labels_ = labels; return self
