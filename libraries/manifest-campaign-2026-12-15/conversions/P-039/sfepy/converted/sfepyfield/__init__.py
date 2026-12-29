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
def mesh_1d(n): return _res([i / _wi(n) for i in range(_wi(n) + 1)])
def solve_poisson_1d(n, source=1.0):
    """Mesh quantities, stiffness diagonals and the solution field
    land in ResidentArray residence; the tridiagonal elimination
    runs over read-back rows and the solution is read back."""
    nn = _wi(n); h = _w(1.0 / nn); N = _wi(nn - 1)
    if N <= 0: return mesh_1d(nn), _res([0.0] * (nn + 1))
    src = _w(source)
    a = _res([0.0] * N); b = _res([2.0 / h] * N); c = _res([0.0] * N); d = _res([src * h] * N)
    a = _res([(-1.0 / h if i > 0 else 0.0) for i in range(N)])
    c = _res([(-1.0 / h if i < N - 1 else 0.0) for i in range(N)])
    for i in range(1, N):
        w = _w(a[i] / b[i-1]); b[i] = _w(b[i] - w * c[i-1]); d[i] = _w(d[i] - w * d[i-1])
    u = _res([0.0] * N); u[N-1] = _w(d[N-1] / b[N-1])
    for i in range(N - 2, -1, -1): u[i] = _w((d[i] - c[i] * u[i+1]) / b[i])
    return mesh_1d(nn), _res([0.0] + list(u) + [0.0])
def l2_norm(u, n):
    h = _w(1.0 / _wi(n)); return _w(math.sqrt(h * math.fsum(v * v for v in _res(u))))
