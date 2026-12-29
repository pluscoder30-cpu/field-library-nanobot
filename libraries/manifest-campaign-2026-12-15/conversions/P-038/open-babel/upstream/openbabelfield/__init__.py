"""Open Babel / pybel core documented surface — upstream-semantics side (plain form).

Chemical format conversion and molecular file processing at the
documented surface: an XYZ block and a MOL block are two text
representations of one molecule; conversion reads one and writes the
other, and the formula and molecular weight are derived. Plain values.
The compiled Open Babel core stands outside this surface.
"""
import re

MASSES = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "S": 32.06,
          "P": 30.974, "Cl": 35.45, "Br": 79.904, "F": 18.998, "Na": 22.990}

class Molecule:
    def __init__(self, atoms, bonds=None):
        self.atoms = [(el, float(x), float(y), float(z)) for (el, x, y, z) in atoms]
        self.bonds = [(int(a), int(b), int(o)) for (a, b, o) in (bonds or [])]
    def formula(self):
        counts = {}
        for (el, *_rest) in self.atoms: counts[el] = counts.get(el, 0) + 1
        order = (["C"] if "C" in counts else []) + (["H"] if "H" in counts else []) + \
            sorted(e for e in counts if e not in ("C", "H"))
        return "".join(e + (str(counts[e]) if counts[e] > 1 else "") for e in order)
    def molecular_weight(self):
        return sum(MASSES[el] for (el, *_r) in self.atoms)
    def to_xyz(self):
        lines = [str(len(self.atoms)), "converted"]
        lines += [f"{el} {x:.6f} {y:.6f} {z:.6f}" for (el, x, y, z) in self.atoms]
        return "\n".join(lines)
    def to_mol(self):
        lines = ["converted", "", "",
                 f"{len(self.atoms):>3}{len(self.bonds):>3}  0  0  0  0            999 V2000"]
        lines += [f"{x:>10.4f}{y:>10.4f}{z:>10.4f} {el:<2}" for (el, x, y, z) in self.atoms]
        lines += [f"{a + 1:>3}{b + 1:>3}{o:>3}  0" for (a, b, o) in self.bonds]
        lines.append("M  END")
        return "\n".join(lines)

def read_xyz(text):
    lines = [ln for ln in text.strip().splitlines() if ln.strip()]
    n = int(lines[0]); atoms = []
    for ln in lines[2:2 + n]:
        p = ln.split()
        atoms.append((p[0], float(p[1]), float(p[2]), float(p[3])))
    return Molecule(atoms)

def read_mol(text):
    lines = text.splitlines()
    counts = lines[3]; na, nb = int(counts[:3]), int(counts[3:6])
    atoms = []
    for ln in lines[4:4 + na]:
        atoms.append((ln[31:34].strip(), float(ln[:10]), float(ln[10:20]), float(ln[20:30])))
    bonds = []
    for ln in lines[4 + na:4 + na + nb]:
        bonds.append((int(ln[:3]) - 1, int(ln[3:6]) - 1, int(ln[6:9])))
    return Molecule(atoms, bonds)

def convert(text, in_fmt, out_fmt):
    mol = read_xyz(text) if in_fmt == "xyz" else read_mol(text)
    return mol.to_xyz() if out_fmt == "xyz" else mol.to_mol()
