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

def diffuse(values, D=1.0, dt=0.01, dx=1.0, steps=1):
    v = _res(values); n = _wi(len(v)); coef = _w(_w(D)*_w(dt)/(_w(dx)*_w(dx)))
    for _ in range(_wi(steps)):
        nv = list(v)
        for i in range(n):
            lap = _w(((v[i+1]-v[i]) if i < n-1 else 0.0) - ((v[i]-v[i-1]) if i > 0 else 0.0))
            nv[i] = _w(v[i] + coef*lap)
        v = _res(nv)
    return v
def face_fluxes(values, D=1.0, dx=1.0):
    v = _res(values); dv, xv = _w(D), _w(dx)
    return _res([-dv*(v[i+1]-v[i])/xv for i in range(len(v)-1)])
def total_mass(values, dx=1.0): return _w(sum(_res(values))*_w(dx))
def max_value(values): return _w(max(_res(values)))
def steady_state(n, left=1.0, right=0.0):
    nn = _wi(n); lv, rv = _w(left), _w(right)
    return _res([lv + (rv-lv)*i/(nn-1) for i in range(nn)])
