import salibfield as m
P = {"num_vars": 2, "names": ["a", "b"], "bounds": [[0.0, 1.0], [0.0, 10.0]]}
def test_sample_shape_bounds():
    X = m.sample(P, 8); assert len(X) == 8 and all(len(r) == 2 for r in X)
    assert all(0.0 <= r[0] <= 1.0 and 0.0 <= r[1] <= 10.0 for r in X)
def test_sample_deterministic():
    assert m.sample(P, 5) == m.sample(P, 5)
def test_correlate_perfect():
    X = [[1.0], [2.0], [3.0], [4.0]]; Y = [2.0, 4.0, 6.0, 8.0]
    assert abs(m.correlate(X, Y)[0] - 1.0) < 1e-12
def test_correlate_negative():
    X = [[1.0], [2.0], [3.0], [4.0]]; Y = [8.0, 6.0, 4.0, 2.0]
    assert abs(m.correlate(X, Y)[0] + 1.0) < 1e-12
def test_correlate_zero_variance():
    X = [[1.0], [1.0], [1.0]]; Y = [1.0, 2.0, 3.0]; assert m.correlate(X, Y) == [0.0]
