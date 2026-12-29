
import math, freesasafield as m
def test_free_atom_matches():
    assert abs(m.atom_sasa((0,0,0), 1.7, []) - m.free_atom_sasa("C")) < 1e-6
def test_free_formula():
    assert abs(m.free_atom_sasa("H") - 4*math.pi*(1.2+1.4)**2) < 1e-9
def test_burial_reduces():
    a = m.atom_sasa((0,0,0), 1.7, [((1.0,0,0), 1.7)])
    assert a < m.free_atom_sasa("C")
def test_total_is_sum():
    pos=[(0.0,0.0,0.0),(2.5,0.0,0.0)]; els=["C","O"]
    assert abs(m.total_sasa(pos, els) - sum(m.per_atom_sasa(pos, els))) < 1e-9
def test_far_atoms_full():
    pos=[(0.0,0.0,0.0),(30.0,0.0,0.0)]; per=m.per_atom_sasa(pos, ["C","C"])
    assert abs(per[0]-m.free_atom_sasa("C")) < 1e-6
def test_probe_zero():
    assert abs(m.free_atom_sasa("C", probe=0.0) - 4*math.pi*1.7**2) < 1e-9
def test_positive(): assert m.total_sasa([(0,0,0)], ["S"]) > 0
def test_radii_order():
    assert m.free_atom_sasa("S") > m.free_atom_sasa("C") > m.free_atom_sasa("H")
