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
RADII = {"C": 1.70, "N": 1.55, "O": 1.52, "H": 1.20, "S": 1.80}
def _sphere_points(n):
    pts = []; ga = math.pi*(3.0 - math.sqrt(5.0))
    for i in range(_wi(n)):
        y = _w(1.0 - (i/(n-1))*2.0); r = _w(math.sqrt(max(0.0, 1.0-y*y))); th = ga*i
        pts.append((_w(math.cos(th)*r), y, _w(math.sin(th)*r)))
    return pts
def atom_sasa(center, radius, others, probe=1.4, npoints=50):
    c = _res(center); R = _w(_w(radius) + _w(probe)); pts = _sphere_points(npoints); exposed = 0
    oth = [(_res(oc), _w(orad)) for (oc, orad) in others]
    for p in pts:
        q = [_w(c[k]+R*p[k]) for k in range(3)]; buried = False
        for (oc, orad) in oth:
            d2 = _w(sum((q[k]-oc[k])**2 for k in range(3)))
            if d2 < (_w(orad+probe))**2: buried = True; break
        if not buried: exposed += 1
    return _w(4.0*math.pi*R*R*_wi(exposed)/_wi(npoints))
def total_sasa(positions, elements, probe=1.4):
    atoms = [(_res(positions[i]), _w(RADII[elements[i]])) for i in range(len(positions))]
    return _w(sum(atom_sasa(c, r, atoms[:i]+atoms[i+1:], probe) for i, (c, r) in enumerate(atoms)))
def per_atom_sasa(positions, elements, probe=1.4):
    atoms = [(_res(positions[i]), _w(RADII[elements[i]])) for i in range(len(positions))]
    return _res([atom_sasa(c, r, atoms[:i]+atoms[i+1:], probe) for i, (c, r) in enumerate(atoms)])
def free_atom_sasa(element, probe=1.4):
    R = _w(_w(RADII[element]) + _w(probe)); return _w(4.0*math.pi*R*R)
