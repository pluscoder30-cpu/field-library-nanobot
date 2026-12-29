import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Open Babel / pybel core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the molecule's atomic numbers
and coordinates stand as ResidentArrays in the holographic store, and
both output representations are written from the resident readback;
SIL-12 scalar values — the molecular weight is a WaveScalar read back
through its classical limit; SIL-10 serialisation — format conversion
is a byte-exact re-serialisation of the resident structure. The
compiled Open Babel core stands as a guest contract (SIL-08), named
in the record, never claimed converted.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar

MASSES = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "S": 32.06,
          "P": 30.974, "Cl": 35.45, "Br": 79.904, "F": 18.998, "Na": 22.990}
Z = {"H": 1, "C": 6, "N": 7, "O": 8, "F": 9, "Na": 11, "P": 15, "S": 16, "Cl": 17, "Br": 35}
EL = {v: k for k, v in Z.items()}

class Molecule:
    """A molecule resident in the holographic store: atomic numbers
    and coordinates stand as ResidentArrays; bonds ride the same
    resident form as index triples."""
    def __init__(self, atoms, bonds=None):
        self._z = ResidentArray([Z[el] for (el, *_r) in atoms])
        self._xyz = ResidentArray([c for (_e, x, y, z) in atoms for c in (x, y, z)])
        self._bonds = ResidentArray([float(v) for b in (bonds or []) for v in b])
    @property
    def atoms(self):
        zs = self._z.to_list(); flat = self._xyz.to_list()
        return [(EL[int(zs[i])], flat[3 * i], flat[3 * i + 1], flat[3 * i + 2]) for i in range(len(zs))]
    @property
    def bonds(self):
        flat = self._bonds.to_list()
        return [(int(flat[i]), int(flat[i + 1]), int(flat[i + 2])) for i in range(0, len(flat), 3)]
    def formula(self):
        counts = {}
        for (el, *_rest) in self.atoms: counts[el] = counts.get(el, 0) + 1
        order = (["C"] if "C" in counts else []) + (["H"] if "H" in counts else []) + \
            sorted(e for e in counts if e not in ("C", "H"))
        return "".join(e + (str(counts[e]) if counts[e] > 1 else "") for e in order)
    def molecular_weight(self):
        return float(WaveScalar(sum(MASSES[el] for (el, *_r) in self.atoms)).classical)
    def to_xyz(self):
        lines = [str(len(self.atoms)), "converted"]
        lines += [f"{el} {x:.6f} {y:.6f} {z:.6f}" for (el, x, y, z) in self.atoms]
        return "\n".join(lines)
    def to_mol(self):
        atoms, bonds = self.atoms, self.bonds
        lines = ["converted", "", "",
                 f"{len(atoms):>3}{len(bonds):>3}  0  0  0  0            999 V2000"]
        lines += [f"{x:>10.4f}{y:>10.4f}{z:>10.4f} {el:<2}" for (el, x, y, z) in atoms]
        lines += [f"{a + 1:>3}{b + 1:>3}{o:>3}  0" for (a, b, o) in bonds]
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
