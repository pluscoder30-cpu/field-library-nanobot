import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""MDTraj core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — every frame's coordinates stand
resident in a ResidentArray in the holographic store, and distances,
angles, RMSD and radius of gyration are computed from the resident
readback, inside the form; SIL-12 scalar values — every reported
analysis quantity is a WaveScalar read back through its classical
limit.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

def _w(x): return float(WaveScalar(float(x)).classical)

class Trajectory:
    """Frames resident in the holographic store (one ResidentArray per frame)."""
    def __init__(self, xyz, n_atoms):
        self._stores = [ResidentArray([float(c) for a in frame for c in a]) for frame in xyz]
        self.n_atoms = n_atoms
    @property
    def n_frames(self): return len(self._stores)
    def frame(self, i):
        flat = self._stores[i].to_list()
        return [flat[a * 3:(a + 1) * 3] for a in range(self.n_atoms)]

def _dist(a, b): return math.sqrt(sum((a[k] - b[k]) ** 2 for k in range(3)))

def compute_distances(traj, pairs):
    return [[_w(_dist(f[i], f[j])) for (i, j) in pairs]
            for f in (traj.frame(t) for t in range(traj.n_frames))]

def compute_angles(traj, triples):
    out = []
    for t in range(traj.n_frames):
        f = traj.frame(t); row = []
        for (i, j, k) in triples:
            u = [f[i][s] - f[j][s] for s in range(3)]
            v = [f[k][s] - f[j][s] for s in range(3)]
            nu = math.sqrt(sum(x * x for x in u)); nv = math.sqrt(sum(x * x for x in v))
            row.append(_w(math.acos(max(-1.0, min(1.0, sum(u[s] * v[s] for s in range(3)) / (nu * nv))))))
        out.append(row)
    return out

def rmsd(traj, ref_frame=0):
    ref = traj.frame(ref_frame); out = []
    for t in range(traj.n_frames):
        f = traj.frame(t)
        msd = sum((f[a][k] - ref[a][k]) ** 2 for a in range(traj.n_atoms) for k in range(3)) / traj.n_atoms
        out.append(_w(math.sqrt(msd)))
    return out

def compute_rg(traj):
    out = []
    for t in range(traj.n_frames):
        f = traj.frame(t)
        com = [sum(a[k] for a in f) / traj.n_atoms for k in range(3)]
        out.append(_w(math.sqrt(sum((a[k] - com[k]) ** 2 for a in f for k in range(3)) / traj.n_atoms)))
    return out
