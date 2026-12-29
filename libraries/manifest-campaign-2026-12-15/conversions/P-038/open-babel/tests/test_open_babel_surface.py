import openbabelfield as ob

WATER_XYZ = """3
water
O 0.000000 0.000000 0.000000
H 0.757000 0.586000 0.000000
H -0.757000 0.586000 0.000000"""

def test_formula_and_weight():
    m = ob.read_xyz(WATER_XYZ)
    assert m.formula() == "H2O"
    assert abs(m.molecular_weight() - (15.999 + 2 * 1.008)) < 1e-9

def test_xyz_roundtrip():
    m = ob.read_xyz(WATER_XYZ)
    m2 = ob.read_xyz(m.to_xyz())
    assert m2.formula() == "H2O" and len(m2.atoms) == 3

def test_mol_conversion_counts():
    mol_text = ob.convert(WATER_XYZ, "xyz", "mol")
    assert "  3  0" in mol_text.splitlines()[3]
    m = ob.read_mol(mol_text)
    assert m.formula() == "H2O"

def test_methane_formula_order():
    ch4 = "5\nmethane\nC 0.0 0.0 0.0\nH 1.0 0.0 0.0\nH -1.0 0.0 0.0\nH 0.0 1.0 0.0\nH 0.0 -1.0 0.0"
    assert ob.read_xyz(ch4).formula() == "CH4"

def test_convert_identity_format():
    out = ob.convert(WATER_XYZ, "xyz", "xyz")
    assert out.splitlines()[0] == "3"
