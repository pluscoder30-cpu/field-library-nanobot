import tifffilefield as m
IMG = [[0, 10, 20], [30, 40, 255]]
def test_roundtrip():
    img, tags = m.imread_bytes(m.imwrite_bytes(IMG)); assert img == IMG
def test_tags():
    img, tags = m.imread_bytes(m.imwrite_bytes(IMG))
    assert tags[256] == 3 and tags[257] == 2 and tags[258] == 8 and tags[279] == 6
def test_deterministic_bytes():
    assert m.imwrite_bytes(IMG) == m.imwrite_bytes(IMG)
def test_header():
    data = m.imwrite_bytes(IMG); assert data[:2] == b"II" and data[2:4] == b"*\x00"
def test_single_pixel():
    img, tags = m.imread_bytes(m.imwrite_bytes([[7]])); assert img == [[7]] and tags[279] == 1
