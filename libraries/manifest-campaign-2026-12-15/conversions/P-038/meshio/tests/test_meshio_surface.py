import meshiofield as mi

PTS = [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 1.0, 0.0]]
CELLS = [[0, 1, 2], [0, 2, 3]]

def test_unit_square_area():
    m = mi.Mesh(PTS, CELLS)
    assert m.cell_areas() == [0.5, 0.5] and m.total_area() == 1.0

def test_centroid():
    m = mi.Mesh(PTS, CELLS)
    assert m.centroid() == [0.5, 0.5, 0.0]

def test_data_mean():
    m = mi.Mesh(PTS, CELLS, {"temp": [1.0, 2.0, 3.0, 4.0]})
    assert m.data_mean("temp") == 2.5

def test_text_roundtrip_shape():
    m = mi.Mesh(PTS, CELLS)
    t = m.to_text()
    assert t.splitlines()[0] == "POINTS 4" and "CELLS 2" in t

def test_single_triangle():
    m = mi.Mesh([[0.0, 0.0, 0.0], [2.0, 0.0, 0.0], [0.0, 2.0, 0.0]], [[0, 1, 2]])
    assert m.total_area() == 2.0
