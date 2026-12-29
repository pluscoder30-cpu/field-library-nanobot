import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""OpenMM documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — atomic coordinates stand resident and force/energy quantities are computed from the resident readback; the bond topology stands resident in the same form — each bond's endpoint indices are seated in a ResidentArray as flat endpoint pairs, the pair set is re-landed from readbacks into a resident store, and every bond-deciding judgement (which pairs carry bond energy, which pairs are excluded from the nonbonded sum, which pairs exert bond forces in the Verlet step) is made over that store's readback alone, never over the caller's plain list; SIL-12 scalar values — energies carried as WaveScalars. Compiled platform bodies stand as guest contracts."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _wi(x): return int(round(_w(x)))
def _bond_pairs(bonds):
    pairs=[]
    for (i,j) in bonds:
        seated=ResidentArray([float(i),float(j)]).to_list()
        pairs.append((_wi(seated[0]),_wi(seated[1])))
    store=ResidentArray([float(c) for p in pairs for c in p]); flat=store.to_list()
    return [(_wi(flat[k]),_wi(flat[k+1])) for k in range(0,len(flat),2)]
def bond_energy(length, k=100.0, r0=1.5):
    rr=_w(ResidentArray([float(length)]).to_list()[0]); return _w(0.5*k*(rr-r0)**2)
def bond_force_scalar(length, k=100.0, r0=1.5):
    rr=_w(ResidentArray([float(length)]).to_list()[0]); return _w(-k*(rr-r0))
def nonbonded_energy(r, eps=0.5, sig=1.0):
    rr=_w(ResidentArray([float(r)]).to_list()[0]); sr6=(sig/rr)**6; return _w(4.0*eps*(sr6*sr6-sr6))
def _dist(a,b): return math.sqrt(sum((a[k]-b[k])**2 for k in range(3)))
def total_energy(positions, bonds, k=100.0, r0=1.5, eps=0.5, sig=1.0):
    pos=_rb(positions); pts=[pos[i:i+3] for i in range(0,len(pos),3)]; total=0.0
    pairs=_bond_pairs(bonds)
    for (i,j) in pairs: total+=bond_energy(_dist(pts[i],pts[j]),k,r0)
    bonded=set(pairs)|set((j,i) for (i,j) in pairs)
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            if (i,j) not in bonded: total+=nonbonded_energy(_dist(pts[i],pts[j]),eps,sig)
    return _w(total)
def verlet_step(positions, velocities, masses, bonds, dt, k=100.0, r0=1.5):
    pos=_rb(positions); vel=_rb(velocities); m=_rb(masses); d=_w(ResidentArray([float(dt)]).to_list()[0])
    pairs=_bond_pairs(bonds)
    def forces(pp):
        pts=[pp[i:i+3] for i in range(0,len(pp),3)]; f=[0.0]*len(pp)
        for (i,j) in pairs:
            dd=[pts[i][t]-pts[j][t] for t in range(3)]; r=_dist(pts[i],pts[j]); fs=bond_force_scalar(r,k,r0)
            for t in range(3):
                fv=fs*dd[t]/r; f[3*i+t]+=fv; f[3*j+t]-=fv
        return f
    f0=forces(pos); np_=[_w(pos[i]+vel[i]*d+0.5*(f0[i]/m[i//3])*d*d) for i in range(len(pos))]
    f1=forces(np_); nv=[_w(vel[i]+0.5*((f0[i]+f1[i])/m[i//3])*d) for i in range(len(pos))]
    return np_, nv
