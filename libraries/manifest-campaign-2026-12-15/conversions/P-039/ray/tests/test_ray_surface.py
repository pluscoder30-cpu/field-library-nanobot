import rayfield as m
def _rt():
    rt = m.Runtime(); rt.remote("square", lambda x: x*x); rt.remote("add", lambda a, b: a+b); return rt
def test_put_get():
    rt = _rt(); oid = rt.put([1.0, 2.0, 3.0]); assert rt.get(oid) == [1.0, 2.0, 3.0]
def test_submit_result():
    rt = _rt(); t = rt.submit("square", 4.0); assert rt.get_result(t) == 16.0
def test_execution_order():
    rt = _rt(); ids = [rt.submit("add", float(i), 1.0) for i in range(3)]
    assert rt.execution_order() == ids
def test_multi_arg():
    rt = _rt(); t = rt.submit("add", 2.0, 3.0); assert rt.get_result(t) == 5.0
def test_ids_distinct():
    rt = _rt(); a = rt.put([1.0]); b = rt.put([2.0]); assert a != b and rt.get(a) != rt.get(b)
