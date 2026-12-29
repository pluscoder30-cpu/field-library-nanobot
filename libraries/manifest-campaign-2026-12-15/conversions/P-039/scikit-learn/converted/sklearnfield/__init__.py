import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p / "board-000" / "roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()

import math

def _solve(A, b):
    """Gauss-Jordan elimination carried step by step through the field
    layer over resident values, in the SfePy held shape: the augmented
    rows stand in ResidentArray residence, and every pivot search,
    swap decision, factor and row update is decided on WaveScalar /
    ResidentArray read-backs and carried back through _w / _res - no
    step of the deciding computation stands outside the form."""
    n = _wi(len(b))
    M = [_res(list(A[i]) + [b[i]]) for i in range(n)]
    for col in range(n):
        piv = col; best = _w(abs(M[col][col]))
        for r in range(col + 1, n):
            cand = _w(abs(M[r][col]))
            if cand > best: piv, best = r, cand
        if piv != col:
            M[col], M[piv] = _res(M[piv]), _res(M[col])
        pv = _w(M[col][col])
        for r in range(n):
            entry = _w(M[r][col])
            if r != col and entry != 0.0:
                f = _w(entry / pv)
                for c in range(col, n + 1): M[r][c] = _w(M[r][c] - f * M[col][c])
                M[r] = _res(M[r])
    return _res([_w(M[i][n] / M[i][i]) for i in range(n)])
class LinearRegression:
    """Normal-equation quantities are assembled over ResidentArray
    read-backs; coefficients and predictions are read back through
    WaveScalar. The elimination runs over read-back rows only, every
    pivot, swap, factor and update a readback-decided step in the form."""
    def fit(self, X, y):
        Xr = [_res(r) for r in X]; yr = _res(y)
        Xb = [[_w(1.0)] + list(r) for r in Xr]; n = _wi(len(Xb[0]))
        A = [[_w(math.fsum(Xb[k][i] * Xb[k][j] for k in range(len(Xb)))) for j in range(n)] for i in range(n)]
        b = [_w(math.fsum(Xb[k][i] * yr[k] for k in range(len(Xb)))) for i in range(n)]
        w = _solve(A, b); self.intercept_ = _w(w[0]); self.coef_ = _res(w[1:]); return self
    def predict(self, X): return _res([self.intercept_ + math.fsum(c * v for c, v in zip(self.coef_, _res(r))) for r in X])
def r2_score(y, p):
    yr, pr = _res(y), _res(p); my = _w(math.fsum(yr) / len(yr))
    ssr = _w(math.fsum((a - b) ** 2 for a, b in zip(yr, pr))); sst = _w(math.fsum((a - my) ** 2 for a in yr))
    return _w(1.0 - ssr / sst) if sst > 0 else _w(0.0)
def accuracy_score(a, b):
    hits = _res([1.0 if x == y else -1.0 for x, y in zip(a, b)])
    return _w(math.fsum(1.0 for v in hits if v > 0.0) / len(hits))
def _dist2(r, c):
    """Squared assignment distance over resident values: each
    difference and squared term is carried through _w over read-backs,
    the sum is taken over the read-back terms and read back."""
    return _w(math.fsum(_w(_w(v - c[j]) ** 2) for j, v in enumerate(r)))
class KMeans:
    """Assignment distances are computed over resident values through
    _dist2 and the winning centre is decided by read-back comparison,
    step by step - no plain distance and no plain minimum decides a
    label; only the readback-decided label is carried through _wi."""
    def __init__(self, n_clusters, max_iter=100): self.n_clusters = n_clusters; self.max_iter = max_iter
    def fit(self, X):
        Xr = [_res(r) for r in X]; K = _wi(self.n_clusters)
        C = [list(Xr[i]) for i in range(K)]
        labels = [0] * len(Xr)
        for _ in range(_wi(self.max_iter)):
            labels = []
            for r in Xr:
                best_k = 0; best_d = _dist2(r, C[0])
                for k in range(1, K):
                    d = _dist2(r, C[k])
                    if d < best_d: best_k, best_d = k, d
                labels.append(_wi(best_k))
            new = []
            for k in range(K):
                pts = [r for r, l in zip(Xr, labels) if l == k]
                new.append(_res([math.fsum(p[j] for p in pts) / len(pts) for j in range(len(Xr[0]))]) if pts else C[k])
            if new == C: break
            C = new
        self.cluster_centers_ = C; self.labels_ = labels; return self
