
import math, pysphfield as m
def test_kernel_values():
    assert abs(m.kernel(0.0, 1.0) - 1.0/math.pi) < 1e-12
    assert m.kernel(2.0, 1.0) == 0.0 and m.kernel(3.5, 1.0) == 0.0
    assert abs(m.kernel(1.0, 1.0) - 0.25/math.pi) < 1e-12
    assert abs(m.kernel(0.5, 1.0) - (1 - 1.5*0.25 + 0.75*0.125)/math.pi) < 1e-12
def test_density_single_and_pair():
    d = m.density([(0.0, 0.0, 0.0)], [2.0], 1.0); assert abs(d[0] - 2.0/math.pi) < 1e-12
    d2 = m.density([(0.0, 0.0, 0.0), (3.0, 0.0, 0.0)], [1.0, 1.0], 1.0)
    assert abs(d2[0] - 1.0/math.pi) < 1e-12 and abs(d2[1] - d2[0]) < 1e-15
def test_pressure():
    assert m.pressure(1002.0, 1000.0, 10.0) == 200.0
    assert m.pressure(1000.0, 1000.0, 10.0) == 0.0
def test_euler_step():
    x, v = m.euler_step([(0.0, 0.0, 0.0)], [(1.0, 0.0, 0.0)], [(0.0, -2.0, 0.0)], 0.5)
    assert v == [[1.0, -1.0, 0.0]] and x == [[0.5, -0.5, 0.0]]
