import math
import mdtrajfield as md

XYZ = [[[0.0, 0.0, 0.0], [3.0, 0.0, 0.0], [3.0, 4.0, 0.0]],
       [[0.0, 0.0, 0.0], [3.0, 0.0, 0.0], [3.0, 4.0, 1.0]]]

def test_distances_345():
    t = md.Trajectory(XYZ, 3)
    d = md.compute_distances(t, [(0, 1), (1, 2), (0, 2)])
    assert d[0] == [3.0, 4.0, 5.0]

def test_right_angle():
    t = md.Trajectory(XYZ, 3)
    a = md.compute_angles(t, [(0, 1, 2)])
    assert abs(a[0][0] - math.pi / 2) < 1e-12

def test_rmsd_zero_and_positive():
    t = md.Trajectory(XYZ, 3)
    r = md.rmsd(t)
    assert r[0] == 0.0 and r[1] > 0.0
    assert abs(r[1] - math.sqrt(1.0 / 3.0)) < 1e-12

def test_rg_positive():
    t = md.Trajectory(XYZ, 3)
    rg = md.compute_rg(t)
    assert all(v > 0 for v in rg) and len(rg) == 2

def test_frames():
    t = md.Trajectory(XYZ, 3)
    assert t.n_frames == 2 and t.frame(1)[2] == [3.0, 4.0, 1.0]
