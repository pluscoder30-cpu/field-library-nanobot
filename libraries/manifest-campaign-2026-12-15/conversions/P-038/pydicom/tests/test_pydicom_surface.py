
import struct, pydicomfield as m
ELS = [(0x0010, 0x0010, "PN", "Doe^John"), (0x0028, 0x0010, "US", 4), (0x0028, 0x0011, "US", 4),
       (0x7FE0, 0x0010, "OW", struct.pack("<8H", 0, 20, 40, 60, 80, 100, 120, 140))]
def test_roundtrip():
    assert m.decode_dataset(m.encode_dataset(ELS)) == ELS
def test_pixel_array():
    assert m.pixel_array(ELS) == [0, 20, 40, 60, 80, 100, 120, 140]
def test_window():
    w = m.apply_window([40, 0, 80], 40, 80)
    assert abs(w[0] - ((40 - 39.5)/79 + 0.5)*255.0) < 1e-9
    assert w[1] == 0.0 or w[1] > 0.0
    assert m.apply_window([10], 40, 80)[0] >= 0.0
def test_stats():
    s = m.pixel_stats([0, 20, 40, 60]); assert s["min"] == 0 and s["max"] == 60 and s["mean"] == 30.0
