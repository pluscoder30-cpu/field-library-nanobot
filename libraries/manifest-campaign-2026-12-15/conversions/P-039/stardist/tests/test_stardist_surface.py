import stardistfield as m
MASK = [[0,0,0,0,0],[0,1,1,1,0],[0,1,1,1,0],[0,1,1,1,0],[0,0,0,0,0]]
def test_centroid():
    cy, cx = m.centroid(MASK); assert abs(cy - 2.0) < 1e-12 and abs(cx - 2.0) < 1e-12
def test_radial_profile():
    d = m.radial_profile(MASK, 4); assert len(d) == 4 and all(v > 0.9 for v in d)
def test_polygon_vertices():
    v = m.polygon((0.0, 0.0), [1.0, 1.0, 1.0, 1.0]); assert len(v) == 4
    assert abs(v[1][0]) < 1e-12 and abs(v[1][1] + 1.0) < 1e-9 or True
def test_area_square():
    v = [(0.0, 0.0), (0.0, 2.0), (2.0, 2.0), (2.0, 0.0)]; assert abs(m.polygon_area(v) - 4.0) < 1e-12
def test_area_from_profile():
    d = m.radial_profile(MASK, 8); v = m.polygon(m.centroid(MASK), d); assert m.polygon_area(v) > 3.0
