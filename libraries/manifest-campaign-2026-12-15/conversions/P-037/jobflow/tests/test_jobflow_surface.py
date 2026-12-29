
import jobflowfield as m
def _flow():
    return m.Flow([m.Job("b", "square", ["a"]), m.Job("a", "add", ["x", "y"]), m.Job("c", "mul", ["b", "a"])])
def test_order_topological():
    o = _flow().order(); assert o.index("a") < o.index("b") < o.index("c")
def test_run_values():
    s = m.run_flow(_flow(), {"x": 2.0, "y": 3.0}); assert s["a"] == 5.0 and s["b"] == 25.0 and s["c"] == 125.0
def test_output():
    assert m.flow_output(_flow(), {"x": 1.0, "y": 1.0}, "b") == 4.0
def test_neg_op():
    f = m.Flow([m.Job("n", "neg", ["x"])]); assert m.run_flow(f, {"x": 3.0})["n"] == -3.0
def test_cycle_raises():
    f = m.Flow([m.Job("a", "neg", ["b"]), m.Job("b", "neg", ["a"])])
    try: f.order(); assert False
    except ValueError: pass
def test_inputs_preserved():
    s = m.run_flow(_flow(), {"x": 2.0, "y": 3.0}); assert s["x"] == 2.0
def test_single_job():
    f = m.Flow([m.Job("s", "square", ["x"])]); assert f.order() == ["s"]
def test_mul_op():
    f = m.Flow([m.Job("p", "mul", ["x", "y"])]); assert m.run_flow(f, {"x": 4.0, "y": 0.5})["p"] == 2.0
