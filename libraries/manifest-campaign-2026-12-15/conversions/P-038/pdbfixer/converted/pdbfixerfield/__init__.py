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

TEMPLATES = {"ALA": ["N", "CA", "C", "O", "CB"], "GLY": ["N", "CA", "C", "O"],
             "SER": ["N", "CA", "C", "O", "CB", "OG"]}
STANDARD = ["ALA", "GLY", "SER", "HOH"]
def find_missing_atoms(residues):
    out = {}
    for i, (resname, atoms) in enumerate(residues):
        if resname in TEMPLATES:
            present = _res([1.0 if t in atoms else 0.0 for t in TEMPLATES[resname]])
            missing = [t for t, p in zip(TEMPLATES[resname], present) if _w(p) < 1.0]
            if missing: out[i] = missing
    return out
def find_nonstandard(residues):
    flags = _res([0.0 if resname in STANDARD else 1.0 for resname, atoms in residues])
    return [i for i, f in enumerate(flags) if _w(f) > 0.0]
def remove_heterogens(atoms, keep_water=False):
    keep = set(TEMPLATES) | ({"HOH"} if keep_water else set())
    flags = _res([1.0 if a[0] in keep else 0.0 for a in atoms])
    return [a for a, f in zip(atoms, flags) if _w(f) > 0.0]
def structure_centre(atoms):
    coords = [_res([a[3], a[4], a[5]]) for a in atoms]
    n = _w(len(atoms))
    return tuple(_w(sum(c[k] for c in coords)/n) for k in range(3))
def count_atoms(atoms): return _wi(len(_res([1.0 for a in atoms])))
