import mbuildfield as mb

def _water():
    c = mb.Compound()
    o = c.add_particle("O", [0.0, 0.0, 0.0])
    h1 = c.add_particle("H", [0.757, 0.586, 0.0])
    h2 = c.add_particle("H", [-0.757, 0.586, 0.0])
    c.add_bond(o, h1); c.add_bond(o, h2)
    return c

def test_counts():
    c = _water()
    assert c.n_particles == 3 and c.n_bonds == 2

def test_center_of_mass():
    com = _water().center_of_mass()
    assert abs(com[0]) < 1e-12 and abs(com[1] - 1.172 / 3) < 1e-9 and abs(com[2]) < 1e-12

def test_translate_moves_com():
    c = _water(); c.translate([1.0, 2.0, 3.0])
    com = c.center_of_mass()
    assert abs(com[0] - 1.0) < 1e-9 and abs(com[2] - 3.0) < 1e-9

def test_rotate_z_quarter_turn():
    c = mb.Compound(); c.add_particle("X", [1.0, 0.0, 0.0]); c.rotate_z(90.0)
    p = c.positions()[0]
    assert abs(p[0]) < 1e-9 and abs(p[1] - 1.0) < 1e-9

def test_bounding_box():
    lo, hi = _water().bounding_box()
    assert lo[0] == -0.757 and hi[0] == 0.757 and hi[1] == 0.586
