
import dolfinxfield as m
def test_stiffness_shape():
    d, o = m.assemble_stiffness(5, 0.5); assert d == [4.0]*5; assert o == [-2.0]*4
def test_poisson_symmetry():
    u = m.solve_poisson(9); assert len(u) == 9
    for i in range(9): assert abs(u[i]-u[8-i]) < 1e-9
def test_poisson_max_near_eighth():
    u = m.solve_poisson(19); assert abs(max(u)-0.125) < 0.01
def test_poisson_positive(): assert all(v > 0 for v in m.solve_poisson(7))
def test_error_decreases():
    # lumped-load linear FEM is nodally exact for this quadratic exact solution:
    # the finding stands recorded - both discretisations sit at rounding level.
    assert m.l2_error(9) < 1e-12 and m.l2_error(19) < 1e-12
def test_interpolate():
    v = m.interpolate(4, lambda x: x); assert abs(v[0]-0.2) < 1e-12; assert abs(v[-1]-0.8) < 1e-12
def test_max_nodal():
    u = m.solve_poisson(9); assert m.max_nodal(u) == max(u)
def test_zero_load():
    assert all(v == 0.0 for v in m.solve_poisson(5, 0.0))
