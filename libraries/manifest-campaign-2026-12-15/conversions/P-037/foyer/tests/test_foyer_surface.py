
import foyerfield as m
def test_carbon_sp3(): assert m.type_atom("C", 4) == "opls_135"
def test_hydrogen(): assert m.type_atom("H", 1) == "opls_140"
def test_oxygen_two_bonds(): assert m.type_atom("O", 2) == "opls_154"
def test_oxygen_one_bond(): assert m.type_atom("O", 1) == "opls_155"
def test_nitrogen(): assert m.type_atom("N", 3) == "opls_267"
def test_unknown_raises():
    try: m.type_atom("Xe", 0); assert False
    except ValueError: pass
def test_apply_forcefield():
    ff = m.apply_forcefield(["C","H"], [4,1])
    assert ff[0]["type"] == "opls_135" and ff[0]["sigma"] == 3.50 and ff[1]["epsilon"] == 0.0300
def test_count_types():
    assert m.count_types(["opls_135","opls_140","opls_140"]) == {"opls_135":1, "opls_140":2}
