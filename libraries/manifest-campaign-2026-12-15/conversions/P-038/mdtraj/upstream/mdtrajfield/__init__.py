"""MDTraj core documented surface — upstream-semantics side (plain form).

Molecular-dynamics trajectory analysis at the documented surface:
frames of coordinates, pairwise distances, angles, RMSD and radius of
gyration, computed on plain nested lists.
"""
import math

class Trajectory:
    def __init__(self, xyz, n_atoms):
        self._xyz = [[[float(c) for c in a] for a in frame] for frame in xyz]
        self.n_atoms = n_atoms
    @property
    def n_frames(self): return len(self._xyz)
    def frame(self, i): return [list(a) for a in self._xyz[i]]

def _dist(a, b): return math.sqrt(sum((a[k] - b[k]) ** 2 for k in range(3)))

def compute_distances(traj, pairs):
    return [[_dist(f[i], f[j]) for (i, j) in pairs] for f in traj._xyz]

def compute_angles(traj, triples):
    out = []
    for f in traj._xyz:
        row = []
        for (i, j, k) in triples:
            u = [f[i][t] - f[j][t] for t in range(3)]
            v = [f[k][t] - f[j][t] for t in range(3)]
            nu = math.sqrt(sum(x * x for x in u)); nv = math.sqrt(sum(x * x for x in v))
            row.append(math.acos(max(-1.0, min(1.0, sum(u[t] * v[t] for t in range(3)) / (nu * nv)))))
        out.append(row)
    return out

def rmsd(traj, ref_frame=0):
    ref = traj._xyz[ref_frame]; out = []
    for f in traj._xyz:
        msd = sum((f[a][k] - ref[a][k]) ** 2 for a in range(traj.n_atoms) for k in range(3)) / traj.n_atoms
        out.append(math.sqrt(msd))
    return out

def compute_rg(traj):
    out = []
    for f in traj._xyz:
        com = [sum(a[k] for a in f) / traj.n_atoms for k in range(3)]
        out.append(math.sqrt(sum((a[k] - com[k]) ** 2 for a in f for k in range(3)) / traj.n_atoms))
    return out
