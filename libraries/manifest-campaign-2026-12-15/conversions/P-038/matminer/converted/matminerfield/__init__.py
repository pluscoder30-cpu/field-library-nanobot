import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""matminer core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the element fractions and the
elemental property columns stand as ResidentArrays in the holographic
store, and every feature is computed from the resident readback;
SIL-12 scalar values — every reported feature is a WaveScalar read
back through its classical limit. The deciding computation (the
fraction-weighted statistics) happens inside the form, over the
readback — never on a plain-value shadow.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import re

ELEMENTS = {"H": (1, 2.20, 1.008), "C": (6, 2.55, 12.011), "N": (7, 3.04, 14.007),
            "O": (8, 3.44, 15.999), "Na": (11, 0.93, 22.990), "Mg": (12, 1.31, 24.305),
            "Al": (13, 1.61, 26.982), "Si": (14, 1.90, 28.085), "Ca": (20, 1.00, 40.078),
            "Ti": (22, 1.54, 47.867), "Fe": (26, 1.83, 55.845), "Cu": (29, 1.90, 63.546),
            "Zn": (30, 1.65, 65.380), "Li": (3, 0.98, 6.940), "Co": (27, 1.88, 58.933)}

def _counts(formula):
    counts = {}
    for el, n in re.findall(r"([A-Z][a-z]?)([0-9]*\.?[0-9]*)", formula):
        if el not in ELEMENTS: raise ValueError(f"unknown element {el}")
        counts[el] = counts.get(el, 0.0) + (float(n) if n else 1.0)
    return counts

class _Composition:
    """A composition resident in the holographic store: fractions and
    the three elemental property columns stand as ResidentArrays."""
    def __init__(self, formula):
        counts = _counts(formula)
        self._els = sorted(counts)
        total = sum(counts.values())
        self._frac = ResidentArray([counts[e] / total for e in self._els])
        self._z = ResidentArray([ELEMENTS[e][0] for e in self._els])
        self._en = ResidentArray([ELEMENTS[e][1] for e in self._els])
        self._mass = ResidentArray([ELEMENTS[e][2] for e in self._els])
        self._counts = ResidentArray([counts[e] for e in self._els])
    def wavg(self, col):
        fr, xs = self._frac.to_list(), col.to_list()
        return float(WaveScalar(sum(f * x for f, x in zip(fr, xs))).classical)
    def wvar(self, col):
        m = self.wavg(col); fr, xs = self._frac.to_list(), col.to_list()
        return float(WaveScalar(sum(f * (x - m) ** 2 for f, x in zip(fr, xs))).classical)

def parse_composition(formula):
    comp = _Composition(formula)
    return {el: f for el, f in zip(comp._els, comp._frac.to_list())}

def featurize(formula):
    comp = _Composition(formula)
    fracs = {el: f for el, f in zip(comp._els, comp._frac.to_list())}
    return {"mean_atomic_number": comp.wavg(comp._z),
            "mean_electronegativity": comp.wavg(comp._en),
            "std_electronegativity": float(WaveScalar(comp.wvar(comp._en) ** 0.5).classical),
            "mean_atomic_mass": comp.wavg(comp._mass),
            "n_elements": float(WaveScalar(float(len(comp._els))).classical),
            "oxygen_fraction": float(WaveScalar(fracs.get("O", 0.0)).classical),
            "is_oxide": float(WaveScalar(1.0 if "O" in fracs else 0.0).classical)}

def formula_mass(formula):
    comp = _Composition(formula)
    cs, ms = comp._counts.to_list(), comp._mass.to_list()
    return float(WaveScalar(sum(c * m for c, m in zip(cs, ms))).classical)
