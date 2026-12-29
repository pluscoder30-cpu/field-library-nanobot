"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

PARAMS = {"opls_135": (3.50, 0.0660), "opls_140": (2.50, 0.0300),
          "opls_154": (3.15, 0.1700), "opls_155": (3.00, 0.1700),
          "opls_267": (3.25, 0.1700), "opls_001": (3.75, 0.1050)}
def type_atom(element, n_bonds, aromatic=False):
    if element == "C" and aromatic: return "opls_145" if False else "opls_001"
    if element == "C" and n_bonds == 4: return "opls_135"
    if element == "C": return "opls_001"
    if element == "H": return "opls_140"
    if element == "O" and n_bonds == 2: return "opls_154"
    if element == "O": return "opls_155"
    if element == "N": return "opls_267"
    raise ValueError("no rule for element " + element)
def type_atoms(elements, bond_counts, aromatic=None):
    aromatic = aromatic or [False]*len(elements)
    return [type_atom(e, b, a) for e, b, a in zip(elements, bond_counts, aromatic)]
def forcefield_params(atom_type):
    if atom_type == "opls_145": return (3.55, 0.0700)
    return PARAMS[atom_type]
def apply_forcefield(elements, bond_counts, aromatic=None):
    types = type_atoms(elements, bond_counts, aromatic)
    return [{"element": e, "type": t, "sigma": forcefield_params(t)[0],
             "epsilon": forcefield_params(t)[1]} for e, t in zip(elements, types)]
def count_types(types):
    out = {}
    for t in types: out[t] = out.get(t, 0) + 1
    return out
