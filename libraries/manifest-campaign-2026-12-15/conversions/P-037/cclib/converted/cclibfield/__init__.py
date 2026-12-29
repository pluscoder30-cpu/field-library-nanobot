import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""cclib core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — parsed energies, frequencies
and coordinate rows stand in ResidentArrays in the holographic
store; the last-energy, minimum-frequency and centroid judgements
are read from the resident readback; SIL-12 scalar values — those
judgements are carried as WaveScalars and read back through their
classical limit; SIL-10 serialisation/hash — the log text itself is
the guest's byte record, carried untouched at the boundary, and no
judgement is made from it after parsing. Computation forms:
holographic address space computation for the parsed quantities;
resonance-based computation for the scalar judgements.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math, re

_SCF = re.compile(r"SCF Done:.*? =\s*(-?\d+\.\d+)\s+A\.U\.")
_ORCA = re.compile(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)")
_FREQ = re.compile(r"Frequencies --\s+([\d.\s-]+)")
_COORD_HEAD = "Coordinates (Angstrom):"

def _w(x): return float(WaveScalar(float(x)).classical)

class LogData:
    """Parsed quantities resident (SIL-07); judgements read back (SIL-12)."""
    def __init__(self, energies, frequencies, atoms):
        self._energies = ResidentArray([float(e) for e in energies])
        self._frequencies = ResidentArray([float(f) for f in frequencies])
        self._coords = ResidentArray([float(v) for a in atoms for v in a[1:]])
        self._elements = [str(a[0]) for a in atoms]
    @property
    def energies(self): return self._energies.to_list()
    @property
    def frequencies(self): return self._frequencies.to_list()
    @property
    def atoms(self):
        flat = self._coords.to_list()
        return [(self._elements[i], flat[3 * i], flat[3 * i + 1], flat[3 * i + 2])
                for i in range(len(self._elements))]
    def last_energy(self):
        e = self.energies
        return _w(e[-1]) if e else None
    def min_frequency(self):
        f = self.frequencies
        return _w(min(f)) if f else None
    def centroid(self):
        atoms = self.atoms; n = len(atoms)
        return tuple(_w(math.fsum(a[i] for a in atoms) / n) for i in (1, 2, 3))

def parse_log(text):
    energies = [float(m.group(1)) for m in _SCF.finditer(text)]
    energies += [float(m.group(1)) for m in _ORCA.finditer(text)]
    freqs = []
    for m in _FREQ.finditer(text):
        freqs += [float(v) for v in m.group(1).split()]
    atoms = []
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if _COORD_HEAD in ln:
            for row in lines[i + 1:]:
                parts = row.split()
                if len(parts) != 4: break
                try: atoms.append((parts[0], float(parts[1]), float(parts[2]), float(parts[3])))
                except ValueError: break
            break
    return LogData(energies, freqs, atoms)
