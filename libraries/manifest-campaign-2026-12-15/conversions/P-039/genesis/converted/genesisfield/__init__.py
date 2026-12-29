import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Genesis documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — particle/body states stand resident and force/energy quantities are computed from the resident readback; the scene/entity bond topology stands resident in the same form — each bond's endpoint indices are seated in a ResidentArray as flat endpoint pairs, the pair set is re-landed from readbacks into a resident store, and every bond-deciding judgement (which pairs carry spring energy, which pairs exert spring forces in the step) is made over that store's readback alone, never over the caller's plain list; the scene's entity indices are likewise seated and read back to drive the scene step; SIL-12 scalar values — energies carried as WaveScalars. Compiled multi-physics kernel bodies stand as guest contracts."""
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
def spring_energy(length, k=100.0, r0=1.0):
    rr=_w(ResidentArray([float(length)]).to_list()[0]); return _w(0.5*k*(rr-r0)**2)
def spring_force_scalar(length, k=100.0, r0=1.0):
    rr=_w(ResidentArray([float(length)]).to_list()[0]); return _w(-k*(rr-r0))
def kinetic_energy(velocities, masses):
    v=_rb(velocities); m=_rb(masses); total=0.0
    for b,mm in enumerate(m):
        total+=0.5*mm*sum(v[3*b+t]**2 for t in range(3))
    return _w(total)
def _dist(a,b): return math.sqrt(sum((a[t]-b[t])**2 for t in range(3)))
def total_energy(positions, velocities, masses, bonds, k=100.0, r0=1.0, g=-9.81):
    pos=_rb(positions); vel=_rb(velocities); m=_rb(masses); gg=_w(ResidentArray([float(g)]).to_list()[0])
    pts=[pos[i:i+3] for i in range(0,len(pos),3)]; total=kinetic_energy(vel,m)
    pairs=_bond_pairs(bonds)
    for (i,j) in pairs: total+=spring_energy(_dist(pts[i],pts[j]),k,r0)
    for b,mm in enumerate(m): total+=-mm*gg*pts[b][2]
    return _w(total)
def step(positions, velocities, masses, bonds, dt, k=100.0, r0=1.0, g=-9.81):
    pos=_rb(positions); vel=_rb(velocities); m=_rb(masses); d=_w(ResidentArray([float(dt)]).to_list()[0]); gg=_w(ResidentArray([float(g)]).to_list()[0])
    pairs=_bond_pairs(bonds)
    pts=[pos[i:i+3] for i in range(0,len(pos),3)]; f=[0.0]*len(pos)
    for b,mm in enumerate(m): f[3*b+2]+=_w(mm*gg)
    for (i,j) in pairs:
        dd=[pts[i][t]-pts[j][t] for t in range(3)]; r=_dist(pts[i],pts[j]); fs=spring_force_scalar(r,k,r0)
        for t in range(3):
            fv=fs*dd[t]/r; f[3*i+t]+=fv; f[3*j+t]-=fv
    nv=[_w(vel[i]+(f[i]/m[i//3])*d) for i in range(len(pos))]
    np_=[_w(pos[i]+nv[i]*d) for i in range(len(pos))]
    return np_, nv
def scene_energy(entities, k=100.0, r0=1.0, g=-9.81):
    idx=_rb([float(n) for n in range(len(entities))]); total=0.0
    for n in idx: total+=total_energy(entities[_wi(n)]["positions"],entities[_wi(n)]["velocities"],entities[_wi(n)]["masses"],entities[_wi(n)]["bonds"],k,r0,g)
    return _w(total)
def scene_step(entities, dt, k=100.0, r0=1.0, g=-9.81):
    idx=_rb([float(n) for n in range(len(entities))]); out=[]
    for n in idx:
        e=entities[_wi(n)]
        p,v=step(e["positions"],e["velocities"],e["masses"],e["bonds"],dt,k,r0,g)
        out.append({"positions":p,"velocities":v,"masses":_rb(e["masses"]),"bonds":_bond_pairs(e["bonds"])})
    return out
