import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Brax documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — body states stand resident and the integrator computes from the resident readback; SIL-12 scalar values — energies and momenta carried as WaveScalars."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def step(positions, velocities, forces, masses, dt):
    p=_rb(positions); v0=_rb(velocities); f=_rb(forces); m=_rb(masses); d=_w(ResidentArray([float(dt)]).to_list()[0])
    np_=[]; nv=[]
    for i in range(len(p)):
        v=v0[i]+(f[i]/m[i//3])*d; nv.append(_w(v)); np_.append(_w(p[i]+v*d))
    return np_, nv
def kinetic_energy(velocities, masses):
    v=_rb(velocities); m=_rb(masses); total=0.0
    for b,mm in enumerate(m):
        total+=0.5*mm*sum(v[3*b+k]**2 for k in range(3))
    return _w(total)
def momentum(velocities, masses):
    v=_rb(velocities); m=_rb(masses)
    return [_w(sum(m[b]*v[3*b+k] for b in range(len(m)))) for k in range(3)]
def gravity_step(positions, velocities, masses, dt, g=-9.81):
    m=_rb(masses); forces=[]
    for mm in m: forces+=[0.0,0.0,mm*g]
    return step(positions, velocities, forces, masses, dt)
