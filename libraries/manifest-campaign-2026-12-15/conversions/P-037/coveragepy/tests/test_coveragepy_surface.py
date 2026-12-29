SRC = "def f(x):\n    if x > 0:\n        return 1\n    return -1\n"
import coveragefield as cv

def test_partial_coverage():
    r = cv.measure(SRC, [("f", (3,))])
    assert r["total"] == 4
    assert r["covered"] == [1, 2, 3]
    assert r["missing"] == [4]
    assert r["percent"] == 0.75

def test_full_coverage():
    r = cv.measure(SRC, [("f", (3,)), ("f", (-2,))])
    assert r["percent"] == 1.0 and r["missing"] == []

def test_hits_count():
    r = cv.measure(SRC, [("f", (3,)), ("f", (5,))])
    assert r["hits"].get(3, 0) == 2
    assert r["hits"].get(2, 0) == 2

def test_arcs():
    r = cv.measure(SRC, [("f", (3,))])
    assert (2, 3) in [tuple(a) for a in r["arcs"]]
