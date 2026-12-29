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
_PHI = _w((1.0 + math.sqrt(5.0)) / 2.0)
def sample(problem, N):
    X = []
    for i in range(_wi(N)):
        row = []
        for j in range(_wi(problem["num_vars"])):
            u = _w(((i + 1) * (_PHI ** (j + 1))) % 1.0)
            lo, hi = _res(problem["bounds"][j]); row.append(_w(lo + u * (hi - lo)))
        X.append(_res(row))
    return X
def correlate(X, Y):
    Yr = _res(Y); n = _wi(len(Yr)); my = _w(math.fsum(Yr) / n); out = []
    for j in range(_wi(len(X[0]))):
        col = _res([row[j] for row in X]); mx = _w(math.fsum(col) / n)
        cov = _w(math.fsum((col[i] - mx) * (Yr[i] - my) for i in range(n)))
        vx = _w(math.fsum((v - mx) ** 2 for v in col)); vy = _w(math.fsum((v - my) ** 2 for v in Yr))
        out.append(_w(cov / math.sqrt(vx * vy)) if vx > 0 and vy > 0 else _w(0.0))
    return _res(out)
