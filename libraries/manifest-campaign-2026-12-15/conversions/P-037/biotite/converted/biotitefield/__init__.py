import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Biotite core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — structure coordinates stand as
rows in a ResidentArray (x, y, z per atom) in the holographic store
and sequence symbols as resident codes; centroid, distances, radius
of gyration and bond judgements are computed from the resident
readback; SIL-12 scalar values — GC content and every measured
quantity are carried as WaveScalars and read back through their
classical limit. Computation forms: holographic address space
computation for coordinates and sequence codes; resonance-based
computation for the measured scalars.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

_COMP = {"A": "T", "T": "A", "C": "G", "G": "C", "U": "A", "N": "N"}
_CODE = {"A": 1.0, "C": 2.0, "G": 3.0, "T": 4.0, "U": 5.0, "N": 6.0}
_DECODE = {v: k for k, v in _CODE.items()}

def _w(x): return float(WaveScalar(float(x)).classical)

class Sequence:
    """Sequence symbols resident as codes (SIL-07); GC read back as a WaveScalar (SIL-12)."""
    def __init__(self, text):
        text = str(text).upper()
        bad = [c for c in text if c not in _COMP]
        if bad: raise ValueError(f"symbols outside the nucleotide alphabet: {bad}")
        self._codes = ResidentArray([_CODE[c] for c in text])
    @property
    def text(self): return "".join(_DECODE[v] for v in self._codes.to_list())
    def __len__(self): return len(self._codes)
    def complement(self): return Sequence("".join(_COMP[c] for c in reversed(self.text)))
    def gc_content(self):
        codes = self._codes.to_list()
        if not codes: return _w(0.0)
        return _w(sum(1 for v in codes if _DECODE[v] in "GC") / len(codes))
    def transcribe(self): return Sequence(self.text.replace("T", "U"))

class AtomArray:
    """Coordinate rows resident (SIL-07); measures read from the readback."""
    def __init__(self, coords, elements):
        flat = [float(v) for c in coords for v in c]
        self._coords = ResidentArray(flat)
        self.elements = [str(e) for e in elements]
    def __len__(self): return len(self._coords) // 3
    @property
    def coords(self):
        flat = self._coords.to_list()
        return [tuple(flat[i:i + 3]) for i in range(0, len(flat), 3)]
    def centroid(self):
        cs = self.coords; n = len(cs)
        return tuple(_w(math.fsum(c[i] for c in cs) / n) for i in range(3))
    def distance(self, i, j):
        cs = self.coords; a, b = cs[i], cs[j]
        return _w(math.sqrt(math.fsum((a[k] - b[k]) ** 2 for k in range(3))))
    def radius_of_gyration(self):
        cs = self.coords; c = self.centroid()
        return _w(math.sqrt(math.fsum(math.fsum((a[k] - c[k]) ** 2 for k in range(3))
                                      for a in cs) / len(cs)))
    def bonds(self, cutoff=1.9):
        out = []
        for i in range(len(self)):
            for j in range(i + 1, len(self)):
                if self.distance(i, j) <= cutoff: out.append((i, j))
        return out
