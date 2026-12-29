"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

TEMPLATES = {"ALA": ["N", "CA", "C", "O", "CB"], "GLY": ["N", "CA", "C", "O"],
             "SER": ["N", "CA", "C", "O", "CB", "OG"]}
STANDARD = ["ALA", "GLY", "SER", "HOH"]
def find_missing_atoms(residues):
    out = {}
    for i, (resname, atoms) in enumerate(residues):
        if resname in TEMPLATES:
            missing = [a for a in TEMPLATES[resname] if a not in atoms]
            if missing: out[i] = missing
    return out
def find_nonstandard(residues):
    return [i for i, (resname, atoms) in enumerate(residues) if resname not in STANDARD]
def remove_heterogens(atoms, keep_water=False):
    keep = set(TEMPLATES) | ({"HOH"} if keep_water else set())
    return [a for a in atoms if a[0] in keep]
def structure_centre(atoms):
    n = len(atoms)
    return tuple(sum(a[3+k] for a in atoms)/n for k in range(3))
def count_atoms(atoms): return len(atoms)
