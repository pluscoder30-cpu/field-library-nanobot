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
def centre_of_mass(positions, masses):
    m = _res(masses); p = [_res(row) for row in positions]
    tot = _w(sum(m)); n = _wi(len(m))
    return tuple(_w(sum(m[i]*p[i][k] for i in range(n))/tot) for k in range(3))
def pairwise_distances(positions):
    p = [_res(row) for row in positions]; out = []
    for i in range(len(p)):
        for j in range(i+1, len(p)):
            out.append(_w(math.sqrt(sum((p[i][k]-p[j][k])**2 for k in range(3)))))
    return _res(out)
def coulomb_matrix(positions, charges):
    p = [_res(row) for row in positions]; z = _res(charges); rows = []
    for i in range(len(p)):
        row = []
        for j in range(len(p)):
            if i == j: row.append(_w(0.5*z[i]**2.4))
            else:
                d = _w(math.sqrt(sum((p[i][k]-p[j][k])**2 for k in range(3))))
                row.append(_w(z[i]*z[j]/d))
        rows.append(_res(row))
    return rows
def descriptor_vector(positions, charges):
    m = coulomb_matrix(positions, charges)
    norms = sorted((_w(math.sqrt(sum(_w(v*v) for v in row))) for row in m), reverse=True)
    return _res(norms)
def soap_like(positions, charges, rcut=6.0):
    ds = pairwise_distances(positions); rc = _w(rcut)
    return _w(sum(math.exp(-d*d/2.0)*math.exp(-((d-rc)**2)) if d < rc else 0.0 for d in ds))
