import meepfield as mp

def test_wave_propagates():
    g = mp.Grid1D(n=120)
    ez = g.run(120)
    assert g.max_field() > 0.5
    assert max(abs(v) for v in ez[60:]) > 0.05  # energy reached the far half

def test_energy_positive_and_bounded():
    g = mp.Grid1D(n=120); g.run(80)
    e = g.field_energy()
    assert 0.0 < e < 500.0

def test_quiet_before_source():
    g = mp.Grid1D(n=60)
    ez = g.run(1)
    assert max(abs(v) for v in ez) < 0.2

def test_deterministic_replay():
    a = mp.Grid1D(n=80).run(60); b = mp.Grid1D(n=80).run(60)
    assert a == b

def test_source_point_excited():
    g = mp.Grid1D(n=80); ez = g.run(40)
    assert abs(ez[g.n // 4]) > 0.0 or g.max_field() > 0.3
