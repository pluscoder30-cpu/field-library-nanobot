import daskfield as dk

G = {"x": 2.0, "y": 3.0, "s": ("add", "x", "y"), "p": ("mul", "s", "x"), "n": ("neg", "p")}

def test_compute_diamond():
    assert dk.compute(G, "s", "p", "n") == (5.0, 10.0, -10.0)

def test_order_deps_first():
    o = dk.order(G)
    assert o.index("x") < o.index("s") < o.index("p") < o.index("n")
    assert o == ["x", "y", "s", "p", "n"]

def test_nested_task_and_literal():
    g = {"a": ("add", ("mul", 2.0, 3.0), 1.0)}
    assert dk.compute(g, "a") == (7.0,)

def test_partitioned_sum():
    parts = dk.partitioned_sum([1.0, 2.0, 3.0, 4.0, 5.0, 6.0], 3)
    assert parts == [3.0, 7.0, 11.0]
    assert sum(parts) == 21.0

def test_cycle_raises():
    g = {"a": ("add", "b", 1.0), "b": ("add", "a", 1.0)}
    try:
        dk.order(g); assert False
    except ValueError:
        pass
