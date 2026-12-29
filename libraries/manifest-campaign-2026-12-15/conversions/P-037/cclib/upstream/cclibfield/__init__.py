"""cclib core documented surface — upstream-semantics side (plain form).

Computational-chemistry output parsing at the documented surface:
single-point / SCF energies, vibrational frequencies and a Cartesian
coordinate block read from log text (Gaussian-style and ORCA-style
lines), carried in a LogData record. Plain values throughout.
"""
import math, re
_SCF = re.compile(r"SCF Done:.*? =\s*(-?\d+\.\d+)\s+A\.U\.")
_ORCA = re.compile(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)")
_FREQ = re.compile(r"Frequencies --\s+([\d.\s-]+)")
_COORD_HEAD = "Coordinates (Angstrom):"

class LogData:
    def __init__(self, energies, frequencies, atoms):
        self.energies = [float(e) for e in energies]
        self.frequencies = [float(f) for f in frequencies]
        self.atoms = [(str(el), float(x), float(y), float(z)) for el, x, y, z in atoms]
    def last_energy(self): return self.energies[-1] if self.energies else None
    def min_frequency(self): return min(self.frequencies) if self.frequencies else None
    def centroid(self):
        n = len(self.atoms)
        return tuple(math.fsum(a[i] for a in self.atoms) / n for i in (1, 2, 3))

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
