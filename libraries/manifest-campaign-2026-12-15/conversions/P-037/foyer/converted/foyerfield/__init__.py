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

PARAMS = {"opls_135": (3.50, 0.0660), "opls_140": (2.50, 0.0300),
          "opls_154": (3.15, 0.1700), "opls_155": (3.00, 0.1700),
          "opls_267": (3.25, 0.1700), "opls_001": (3.75, 0.1050)}
def type_atom(element, n_bonds, aromatic=False):
    nb = _wi(n_bonds)
    if element == "C" and aromatic: return "opls_001"
    if element == "C" and nb == 4: return "opls_135"
    if element == "C": return "opls_001"
    if element == "H": return "opls_140"
    if element == "O" and nb == 2: return "opls_154"
    if element == "O": return "opls_155"
    if element == "N": return "opls_267"
    raise ValueError("no rule for element " + element)
def type_atoms(elements, bond_counts, aromatic=None):
    aromatic = aromatic or [False]*len(elements)
    counts = _res(bond_counts)
    return [type_atom(e, counts[i], a) for i, (e, a) in enumerate(zip(elements, aromatic))]
def forcefield_params(atom_type):
    if atom_type == "opls_145": return (_w(3.55), _w(0.0700))
    s, e = PARAMS[atom_type]; return (_w(s), _w(e))
def apply_forcefield(elements, bond_counts, aromatic=None):
    types = type_atoms(elements, bond_counts, aromatic)
    out = []
    for e, t in zip(elements, types):
        s, ep = forcefield_params(t)
        out.append({"element": e, "type": t, "sigma": s, "epsilon": ep})
    return out
def count_types(types):
    out = {}
    for t in types: out[t] = _wi(out.get(t, 0)) + 1
    return out
