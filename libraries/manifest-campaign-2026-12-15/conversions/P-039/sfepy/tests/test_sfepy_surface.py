import sfepyfield as m
def test_mesh():
    assert m.mesh_1d(4) == [0.0, 0.25, 0.5, 0.75, 1.0]
def test_solution_shape_bc():
    x, u = m.solve_poisson_1d(8); assert len(u) == 9 and u[0] == 0.0 and u[-1] == 0.0
def test_solution_peak():
    x, u = m.solve_poisson_1d(8)
    # exact solution of -u''=1 on (0,1) is x(1-x)/2, peak 0.125 at centre
    assert abs(u[4] - 0.125) < 0.01
def test_symmetry():
    x, u = m.solve_poisson_1d(8); assert all(abs(u[i] - u[8-i]) < 1e-12 for i in range(9))
def test_norm_positive():
    x, u = m.solve_poisson_1d(8); assert m.l2_norm(u, 8) > 0.0
