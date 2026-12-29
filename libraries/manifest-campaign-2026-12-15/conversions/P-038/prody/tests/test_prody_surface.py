
import math, prodyfield as m
A = [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)]
B = [(x+1.0, y, z) for x, y, z in A]
def test_centroid():
    c = m.centroid(A); assert all(abs(v - 0.25) < 1e-12 for v in c)
def test_rmsd_translation():
    assert abs(m.rmsd(A, B) - 1.0) < 1e-12
    assert abs(m.rmsd_aligned(A, B)) < 1e-12
def test_rmsd_self_zero():
    assert m.rmsd(A, A) == 0.0
def test_radius_of_gyration():
    assert abs(m.radius_of_gyration(A) - math.sqrt(0.5625)) < 1e-9
def test_distance_matrix():
    dm = m.distance_matrix(A); assert dm[0][0] == 0.0; assert abs(dm[1][2] - math.sqrt(2.0)) < 1e-12; assert dm[2][3] == dm[3][2]
