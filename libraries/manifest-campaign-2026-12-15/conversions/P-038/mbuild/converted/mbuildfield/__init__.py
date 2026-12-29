import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""mBuild core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the assembled coordinates stand
as rows in a ResidentArray in the holographic store; translation and
rotation are computed from the resident readback and the result
re-lands as a new ResidentArray, so every derived quantity (centre of
mass, bounding box) is computed from the form's readback; the bonding
quantities stand resident in the same form — each bond's endpoint
indices land in a ResidentArray (flat endpoint pairs) and every
bond-deciding judgement, the bond count included, is read back from
that store; SIL-12 scalar values — derived quantities are
WaveScalars read back through their classical limit.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

def _w(x): return float(WaveScalar(float(x)).classical)
def _wi(x): return int(round(_w(x)))

class Compound:
    def __init__(self):
        self._names = []; self._store = ResidentArray([])
        self._bond_store = ResidentArray([])
    def _rows(self):
        flat = self._store.to_list()
        return [flat[i:i + 3] for i in range(0, len(flat), 3)]
    def _land(self, rows):
        self._store = ResidentArray([c for r in rows for c in r])
    def _bond_pairs(self):
        flat = self._bond_store.to_list()
        return [( _wi(flat[k]), _wi(flat[k + 1])) for k in range(0, len(flat), 2)]
    def add_particle(self, name, pos):
        rows = self._rows(); rows.append([float(c) for c in pos])
        self._names.append(name); self._land(rows)
        return len(self._names) - 1
    def add_bond(self, i, j):
        pair = ResidentArray([float(i), float(j)]).to_list()
        seated = [_wi(pair[0]), _wi(pair[1])]
        pairs = self._bond_pairs(); pairs.append((seated[0], seated[1]))
        self._bond_store = ResidentArray([float(c) for p in pairs for c in p])
    @property
    def bonds(self): return self._bond_pairs()
    def translate(self, vec):
        v = ResidentArray([float(c) for c in vec]).to_list()
        self._land([[p[k] + v[k] for k in range(3)] for p in self._rows()])
    def rotate_z(self, degrees):
        th = math.radians(degrees); c, s = math.cos(th), math.sin(th)
        self._land([[c * p[0] - s * p[1], s * p[0] + c * p[1], p[2]] for p in self._rows()])
    @property
    def n_particles(self): return len(self._names)
    @property
    def n_bonds(self): return _wi(len(self._bond_store.to_list()) / 2)
    def positions(self): return self._rows()
    def center_of_mass(self):
        rows = self._rows(); n = len(rows)
        return [_w(sum(p[k] for p in rows) / n) for k in range(3)]
    def bounding_box(self):
        rows = self._rows()
        lo = [_w(min(p[k] for p in rows)) for k in range(3)]
        hi = [_w(max(p[k] for p in rows)) for k in range(3)]
        return lo, hi
