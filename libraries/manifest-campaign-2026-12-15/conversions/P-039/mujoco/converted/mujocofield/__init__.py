import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""MuJoCo documented surface — converted, field form. The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.
Roads: SIL-07 value arrays — joint/body states stand resident as DBW states in motion and the step/contact judgements are computed from the resident readback; the actuator control/gain pairs and the contact penetration list stand resident in the same form — each pair is seated in a ResidentArray and re-landed as a resident store, and every actuator/contact judgement is made over that store's readback alone, never over the caller's plain list; SIL-12 scalar values — forces and energies carried as WaveScalars. Contact stands at the φ⁻² floor, never a resting true zero. The compiled C engine body stands as a guest contract."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math
PHI = (1.0 + math.sqrt(5.0)) / 2.0
PHI_INV2 = PHI ** -2
def _w(x): return float(WaveScalar(float(x)).classical)
def _rb(vals): return [_w(v) for v in ResidentArray([float(v) for v in vals]).to_list()]
def _pairs(a, b):
    pairs = []
    for (x, y) in zip(a, b):
        seated = ResidentArray([float(x), float(y)]).to_list()
        pairs.append((_w(seated[0]), _w(seated[1])))
    store = ResidentArray([float(c) for p in pairs for c in p]); flat = store.to_list()
    return [(_w(flat[k]), _w(flat[k+1])) for k in range(0, len(flat), 2)]
def actuator_force(control, gain=10.0):
    c, g = _pairs([control], [gain])[0]; return _w(g * c)
def actuator_forces(controls, gains):
    return [_w(g * c) for (c, g) in _pairs(controls, gains)]
def contact_force(penetration, stiffness=100.0):
    p = _w(ResidentArray([float(penetration)]).to_list()[0]); s = _w(ResidentArray([float(stiffness)]).to_list()[0])
    floor = _w(PHI_INV2); return _w(s * max(p, floor))
def contact_forces(penetrations, stiffness=100.0):
    pens = _rb(penetrations); s = _w(ResidentArray([float(stiffness)]).to_list()[0])
    return [_w(s * max(p, _w(PHI_INV2))) for p in pens]
def kinetic_energy(velocities, masses):
    v = _rb(velocities); m = _rb(masses); total = 0.0
    for b, mm in enumerate(m):
        total += 0.5 * mm * sum(v[3*b+k]**2 for k in range(3))
    return _w(total)
def joint_step(qpos, qvel, torque, mass, dt):
    q, v0, t, m, d = _rb([qpos, qvel, torque, mass, dt])
    v = _w(v0 + (t / m) * d); return _w(q + v * d), v
def step(positions, velocities, forces, masses, dt):
    p = _rb(positions); v0 = _rb(velocities); f = _rb(forces); m = _rb(masses); d = _w(ResidentArray([float(dt)]).to_list()[0])
    np_ = []; nv = []
    for i in range(len(p)):
        v = _w(v0[i] + (f[i] / m[i//3]) * d); nv.append(v); np_.append(_w(p[i] + v * d))
    return np_, nv
