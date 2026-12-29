"""mBuild core documented surface — upstream-semantics side (plain form).

Assembly of reusable molecular components at the documented surface: a
compound holds named particles at positions, bonds between them, and
derived quantities (centre of mass, bounding box) are computed from
the plain coordinate list.
"""
import math

class Compound:
    def __init__(self):
        self._names = []; self._pos = []; self._bonds = []
    def add_particle(self, name, pos):
        self._names.append(name); self._pos.append([float(c) for c in pos])
        return len(self._names) - 1
    def add_bond(self, i, j):
        self._bonds.append((int(i), int(j)))
    def translate(self, vec):
        self._pos = [[p[k] + float(vec[k]) for k in range(3)] for p in self._pos]
    def rotate_z(self, degrees):
        th = math.radians(degrees); c, s = math.cos(th), math.sin(th)
        self._pos = [[c * p[0] - s * p[1], s * p[0] + c * p[1], p[2]] for p in self._pos]
    @property
    def n_particles(self): return len(self._names)
    @property
    def n_bonds(self): return len(self._bonds)
    def positions(self): return [list(p) for p in self._pos]
    def center_of_mass(self):
        n = len(self._pos)
        return [sum(p[k] for p in self._pos) / n for k in range(3)]
    def bounding_box(self):
        lo = [min(p[k] for p in self._pos) for k in range(3)]
        hi = [max(p[k] for p in self._pos) for k in range(3)]
        return lo, hi
