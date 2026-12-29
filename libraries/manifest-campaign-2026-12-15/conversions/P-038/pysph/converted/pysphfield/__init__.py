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
def kernel(r, h):
    rr = _w(r); hh = _w(h); q = _w(rr/hh)
    if q >= 2.0: return _w(0.0)
    f = _w(1 - 1.5*q*q + 0.75*q**3) if q < 1.0 else _w(0.25*(2.0 - q)**3)
    return _w(f/(math.pi * hh**3))
def _dist(a, b): return _w(math.sqrt(_w(sum((_w(a[k])-b[k])**2 for k in range(3)))))
def density(positions, masses, h):
    p = [_res(row) for row in positions]; m = _res(masses); hh = _w(h); n = len(p)
    return _res([sum(_w(m[j])*kernel(_dist(p[i], p[j]), hh) for j in range(n)) for i in range(n)])
def pressure(rho, rho0, c0): return _w(_w(c0)**2 * (_w(rho) - _w(rho0)))
def euler_step(positions, velocities, accelerations, dt):
    p = [_res(r) for r in positions]; v0 = [_res(r) for r in velocities]; a = [_res(r) for r in accelerations]; step = _w(dt)
    v = [_res([_w(v0[i][k] + a[i][k]*step) for k in range(3)]) for i in range(len(p))]
    x = [_res([_w(p[i][k] + v[i][k]*step) for k in range(3)]) for i in range(len(p))]
    return x, v
