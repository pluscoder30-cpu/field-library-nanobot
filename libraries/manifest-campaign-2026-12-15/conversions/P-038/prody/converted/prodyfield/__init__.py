import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock()
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()
def _stamp(): return _CLOCK.stamp()

import math
def _coords(coords): return [_res(row) for row in coords]
def centroid(coords):
    p = _coords(coords); n = _w(len(p))
    return tuple(_w(sum(c[k] for c in p)/n) for k in range(3))
def rmsd(a, b):
    pa, pb = _coords(a), _coords(b); n = _w(len(pa))
    return _w(math.sqrt(_w(sum(sum((_w(pa[i][k])-pb[i][k])**2 for k in range(3)) for i in range(len(pa)))/n)))
def rmsd_aligned(a, b):
    ca, cb = centroid(a), centroid(b)
    aa = [tuple(_w(c[k]-ca[k]) for k in range(3)) for c in _coords(a)]
    bb = [tuple(_w(c[k]-cb[k]) for k in range(3)) for c in _coords(b)]
    return rmsd(aa, bb)
def radius_of_gyration(coords):
    p = _coords(coords); c = centroid(coords); n = _w(len(p))
    return _w(math.sqrt(_w(sum(sum((_w(pt[k])-c[k])**2 for k in range(3)) for pt in p)/n)))
def distance_matrix(coords):
    p = _coords(coords); n = len(p)
    return [_res([math.sqrt(sum((_w(p[i][k])-p[j][k])**2 for k in range(3))) for j in range(n)]) for i in range(n)]
