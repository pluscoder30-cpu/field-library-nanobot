
import pdbfixerfield as m
RES = [("ALA", ["N", "CA", "C"]), ("GLY", ["N", "CA", "C", "O"]), ("MSE", ["N", "CA"]), ("SER", ["N", "CA", "C", "O", "CB", "OG"])]
ATOMS = [("ALA", "N", "N", 0.0, 0.0, 0.0), ("ALA", "CA", "C", 1.5, 0.0, 0.0), ("HOH", "O", "O", 3.0, 3.0, 3.0), ("LIG", "C1", "C", 5.0, 5.0, 5.0)]
def test_missing_atoms():
    assert m.find_missing_atoms(RES) == {0: ["O", "CB"]}
def test_nonstandard():
    assert m.find_nonstandard(RES) == [2]
def test_remove_heterogens():
    assert len(m.remove_heterogens(ATOMS)) == 2
    assert len(m.remove_heterogens(ATOMS, keep_water=True)) == 3
def test_centre():
    c = m.structure_centre(ATOMS[:2]); assert abs(c[0] - 0.75) < 1e-12 and abs(c[1]) < 1e-12
def test_count():
    assert m.count_atoms(ATOMS) == 4
