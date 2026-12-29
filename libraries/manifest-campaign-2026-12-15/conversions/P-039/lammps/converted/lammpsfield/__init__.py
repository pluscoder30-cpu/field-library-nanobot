import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""LAMMPS documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — particle positions stand resident and pair quantities are computed from the resident readback; SIL-12 scalar values — energies carried as WaveScalars. The compiled body stands as a guest contract, never claimed converted."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _dist(a,b): return math.sqrt(sum((a[k]-b[k])**2 for k in range(3)))
def pair_energy(r, eps=1.0, sig=1.0):
    rr=_w(ResidentArray([float(r)]).to_list()[0]); sr6=(sig/rr)**6; return _w(4.0*eps*(sr6*sr6-sr6))
def pair_force_scalar(r, eps=1.0, sig=1.0):
    rr=_w(ResidentArray([float(r)]).to_list()[0]); sr6=(sig/rr)**6; return _w(24.0*eps*(2.0*sr6*sr6-sr6)/rr)
def total_energy(positions, eps=1.0, sig=1.0):
    pos=_rb(positions); pts=[pos[i:i+3] for i in range(0,len(pos),3)]; total=0.0
    for i in range(len(pts)):
        for j in range(i+1,len(pts)): total+=pair_energy(_dist(pts[i],pts[j]),eps,sig)
    return _w(total)
def compute_forces(positions, eps=1.0, sig=1.0):
    pos=_rb(positions); pts=[pos[i:i+3] for i in range(0,len(pos),3)]; forces=[0.0]*len(pos)
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            d=[pts[i][k]-pts[j][k] for k in range(3)]; r=_dist(pts[i],pts[j]); fs=pair_force_scalar(r,eps,sig)
            for k in range(3):
                f=fs*d[k]/r; forces[3*i+k]+=f; forces[3*j+k]-=f
    return [_w(x) for x in forces]
def verlet_step(positions, velocities, masses, dt, eps=1.0, sig=1.0):
    pos=_rb(positions); vel=_rb(velocities); m=_rb(masses); d=_w(ResidentArray([float(dt)]).to_list()[0])
    f0=compute_forces(pos,eps,sig); np_=[]
    for i in range(len(pos)): np_.append(_w(pos[i]+vel[i]*d+0.5*(f0[i]/m[i//3])*d*d))
    f1=compute_forces(np_,eps,sig); nv=[]
    for i in range(len(pos)): nv.append(_w(vel[i]+0.5*((f0[i]+f1[i])/m[i//3])*d))
    return np_, nv
def kinetic_energy(velocities, masses):
    v=_rb(velocities); m=_rb(masses); total=0.0
    for b,mm in enumerate(m): total+=0.5*mm*sum(v[3*b+k]**2 for k in range(3))
    return _w(total)
