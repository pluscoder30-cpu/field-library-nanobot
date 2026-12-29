
import polarsfield as m
def frame(): return m.Frame({"g": [1.0, 1.0, 2.0, 2.0], "x": [1.0, 2.0, 3.0, 4.0], "y": [10.0, 20.0, 30.0, 40.0]})
def test_shape_and_column():
    f = frame(); assert f.height == 4 and f.width == 3; assert f.column("x") == [1.0, 2.0, 3.0, 4.0]
def test_aggregates():
    f = frame(); assert f.sum("x") == 10.0; assert f.mean("x") == 2.5
def test_group_mean():
    assert frame().group_mean("g", "y") == {1.0: 15.0, 2.0: 35.0}
def test_filter_and_sort():
    f = frame().filter([True, False, True, False]); assert f.column("x") == [1.0, 3.0]
    s = frame().sort_by("y", descending=True); assert s.column("y") == [40.0, 30.0, 20.0, 10.0]
def test_with_column_head_rows():
    f = frame().with_column("z", [5.0, 6.0, 7.0, 8.0]); assert f.width == 4
    assert frame().head(2).to_rows() == [(1.0, 1.0, 10.0), (1.0, 2.0, 20.0)]
    assert frame().select(["x"]).width == 1
