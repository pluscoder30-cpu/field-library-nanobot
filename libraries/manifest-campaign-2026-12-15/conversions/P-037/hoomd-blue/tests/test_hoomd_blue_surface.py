
import hoomdfield as m
POS=[(0.0,0.0,0.0),(1.2,0.0,0.0),(2.6,0.3,0.0)]
def test_lj_minimum():
    import math
    rmin = 2**(1/6); assert abs(m.lj_energy(rmin) + 1.0) < 1e-9
def test_lj_zero_at_sigma():
    assert abs(m.lj_energy(1.0)) < 1e-12
def test_force_balance():
    f, e = m.compute_forces(POS)
    for k in range(3): assert abs(sum(row[k] for row in f)) < 1e-9
def test_cutoff_no_force():
    f, e = m.compute_forces([(0,0,0),(5.0,0,0)]); assert f == [[0.0]*3, [0.0]*3] and e == 0.0
def test_repulsion_close():
    f, e = m.compute_forces([(0,0,0),(0.9,0,0)]); assert f[0][0] < 0 and e > 0
def test_kinetic():
    assert m.kinetic_energy([(3.0,4.0,0.0)]) == 12.5
def test_verlet_free():
    out = m.verlet_step([(0,0,0)], [(1.0,0,0)], [[0.0]*3], 0.5)
    assert abs(out[0][0]-0.5) < 1e-12
def test_verlet_accel():
    out = m.verlet_step([(0,0,0)], [(0.0,0,0)], [[2.0,0,0]], 1.0)
    assert abs(out[0][0]-1.0) < 1e-12
