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
def assemble_stiffness(n, h=1.0):
    nn = _wi(n); hv = _w(h)
    return _res([2.0/hv]*nn), _res([-1.0/hv]*(nn-1))
def solve_poisson(n, f=1.0):
    nn = _wi(n); fv = _w(f); h = _w(1.0/(nn+1))
    diag, off = assemble_stiffness(nn, h)
    diag = _res(diag); off = _res(off); b = _res([fv*h]*nn)
    c = [0.0]*nn; d = [0.0]*nn
    c[0] = _w(off[0]/diag[0]); d[0] = _w(b[0]/diag[0])
    for i in range(1, nn):
        den = _w(diag[i] - off[i-1]*c[i-1])
        c[i] = _w(off[i]/den) if i < nn-1 else 0.0
        d[i] = _w((b[i] - off[i-1]*d[i-1])/den)
    u = [0.0]*nn; u[-1] = d[-1]
    for i in range(nn-2, -1, -1): u[i] = _w(d[i] - c[i]*u[i+1])
    return _res(u)
def interpolate(n, fn):
    nn = _wi(n); h = _w(1.0/(nn+1)); return _res([fn((i+1)*h) for i in range(nn)])
def l2_error(n):
    u = solve_poisson(n, 1.0); nn = _wi(n); h = _w(1.0/(nn+1))
    exact = _res([0.5*x*(1-x) for x in [(i+1)*h for i in range(nn)]])
    return _w(math.sqrt(h*sum((_w(a)-_w(b))**2 for a, b in zip(u, exact))))
def max_nodal(u): return _w(max(_res(u)))
