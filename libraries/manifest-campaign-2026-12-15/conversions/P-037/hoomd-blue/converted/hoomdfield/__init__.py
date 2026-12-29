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
def lj_energy(r, sigma=1.0, epsilon=1.0):
    rv = _w(r)
    if rv <= 0: raise ValueError("r must be positive")
    sr6 = _w((_w(sigma)/rv)**6); return _w(4.0*_w(epsilon)*(sr6*sr6 - sr6))
def lj_force_scalar(r, sigma=1.0, epsilon=1.0):
    rv = _w(r); sr6 = _w((_w(sigma)/rv)**6)
    return _w(24.0*_w(epsilon)*(2.0*sr6*sr6 - sr6)/rv)
def compute_forces(positions, box=None, sigma=1.0, epsilon=1.0, rcut=2.5):
    pos = [_res(p) for p in positions]; n = _wi(len(pos))
    forces = [[0.0]*3 for _ in range(n)]; energy = _w(0.0); rc = _w(rcut)
    for i in range(n):
        for j in range(i+1, n):
            d = _res([pos[i][k]-pos[j][k] for k in range(3)])
            if box:
                d = _res([d[k] - _w(box[k])*round(d[k]/_w(box[k])) for k in range(3)])
            r = _w(math.sqrt(sum(_w(v*v) for v in d)))
            if r < rc and r > 0:
                f = lj_force_scalar(r, sigma, epsilon)
                for k in range(3):
                    forces[i][k] = _w(forces[i][k] + f*d[k]/r); forces[j][k] = _w(forces[j][k] - f*d[k]/r)
                energy = _w(energy + lj_energy(r, sigma, epsilon))
    return [_res(row) for row in forces], energy
def verlet_step(positions, velocities, forces, dt, mass=1.0):
    pos = [_res(p) for p in positions]; vel = [_res(v) for v in velocities]; frc = [_res(f) for f in forces]
    dtv, mv = _w(dt), _w(mass)
    rows = [_res([_w(pos[i][k] + vel[i][k]*dtv + 0.5*frc[i][k]/mv*dtv*dtv) for k in range(3)]) for i in range(len(pos))]
    return rows
def kinetic_energy(velocities, mass=1.0):
    vel = [_res(v) for v in velocities]
    return _w(0.5*_w(mass)*sum(_w(v*v) for row in vel for v in row))
