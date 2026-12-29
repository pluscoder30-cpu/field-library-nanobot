import pywtfield as m
def test_dwt_known():
    a, d = m.dwt([1.0, 1.0, 2.0, 2.0])
    assert abs(a[0] - 2**0.5) < 1e-12 and abs(a[1] - 2*2**0.5) < 1e-12
    assert all(abs(v) < 1e-12 for v in d)
def test_roundtrip():
    x = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
    a, d = m.dwt(x); assert all(abs(p-q) < 1e-12 for p, q in zip(m.idwt(a, d), x))
def test_wavedec_roundtrip():
    x = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
    c = m.wavedec(x, 2); assert all(abs(p-q) < 1e-12 for p, q in zip(m.waverec(c), x))
def test_energy_preserved():
    x = [1.0, 2.0, 3.0, 4.0]
    a, d = m.dwt(x); assert abs(m.energy(x) - (m.energy(a) + m.energy(d))) < 1e-9
def test_odd_length_rejected():
    try: m.dwt([1.0, 2.0, 3.0]); assert False
    except ValueError: pass
