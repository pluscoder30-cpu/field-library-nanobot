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
_S = _w(math.sqrt(2.0))
def dwt(data):
    vals = _res(data)
    if _wi(len(vals)) % 2: raise ValueError("even length required")
    a, d = [], []
    for i in range(0, len(vals), 2):
        pair = _res([vals[i], vals[i+1]])
        a.append(_w((pair[0] + pair[1]) / _S)); d.append(_w((pair[0] - pair[1]) / _S))
    return _res(a), _res(d)
def idwt(cA, cD):
    A, D = _res(cA), _res(cD)
    out = []
    for a, d in zip(A, D):
        out.append(_w((a + d) / _S)); out.append(_w((a - d) / _S))
    return _res(out)
def wavedec(data, level):
    cur = _res(data); details = []
    for _ in range(_wi(level)):
        cur, det = dwt(cur); details.append(det)
    return [cur] + details[::-1]
def waverec(coeffs):
    cur = _res(coeffs[0])
    for det in coeffs[1:]:
        cur = idwt(cur, det)
    return cur
def energy(data): return _w(math.fsum(v*v for v in _res(data)))
