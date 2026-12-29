"""matminer core documented surface — upstream-semantics side (plain form).

Materials-data featurisation at the documented surface: a composition
record is parsed into element fractions, and a feature vector of
fraction-weighted elemental statistics is derived. Plain values.
"""
import re

# element: (atomic number, electronegativity, atomic mass)
ELEMENTS = {"H": (1, 2.20, 1.008), "C": (6, 2.55, 12.011), "N": (7, 3.04, 14.007),
            "O": (8, 3.44, 15.999), "Na": (11, 0.93, 22.990), "Mg": (12, 1.31, 24.305),
            "Al": (13, 1.61, 26.982), "Si": (14, 1.90, 28.085), "Ca": (20, 1.00, 40.078),
            "Ti": (22, 1.54, 47.867), "Fe": (26, 1.83, 55.845), "Cu": (29, 1.90, 63.546),
            "Zn": (30, 1.65, 65.380), "Li": (3, 0.98, 6.940), "Co": (27, 1.88, 58.933)}

def parse_composition(formula):
    parts = re.findall(r"([A-Z][a-z]?)([0-9]*\.?[0-9]*)", formula)
    counts = {}
    for el, n in parts:
        if el not in ELEMENTS: raise ValueError(f"unknown element {el}")
        counts[el] = counts.get(el, 0.0) + (float(n) if n else 1.0)
    total = sum(counts.values())
    return {el: c / total for el, c in counts.items()}

def _wavg(fracs, idx):
    return sum(f * ELEMENTS[el][idx] for el, f in fracs.items())

def _wvar(fracs, idx):
    m = _wavg(fracs, idx)
    return sum(f * (ELEMENTS[el][idx] - m) ** 2 for el, f in fracs.items())

def featurize(formula):
    fracs = parse_composition(formula)
    return {"mean_atomic_number": _wavg(fracs, 0),
            "mean_electronegativity": _wavg(fracs, 1),
            "std_electronegativity": _wvar(fracs, 1) ** 0.5,
            "mean_atomic_mass": _wavg(fracs, 2),
            "n_elements": float(len(fracs)),
            "oxygen_fraction": fracs.get("O", 0.0),
            "is_oxide": 1.0 if "O" in fracs else 0.0}

def formula_mass(formula):
    fracs = parse_composition(formula)
    total_atoms = sum(re.findall(r"[0-9.]+", formula) and [float(x) for x in re.findall(r"(?<=[A-Za-z])([0-9]*\.?[0-9]*)", formula) if x] or [])
    counts = {}
    for el, n in re.findall(r"([A-Z][a-z]?)([0-9]*\.?[0-9]*)", formula):
        counts[el] = counts.get(el, 0.0) + (float(n) if n else 1.0)
    return sum(c * ELEMENTS[el][2] for el, c in counts.items())
