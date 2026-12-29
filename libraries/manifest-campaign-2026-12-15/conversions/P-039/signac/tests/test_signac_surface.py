import signacfield as m
def test_id_stable_and_key_order():
    assert m.job_id({"a": 1, "b": 2.0}) == m.job_id({"b": 2.0, "a": 1})
def test_id_sensitive():
    assert m.job_id({"a": 1}) != m.job_id({"a": 2})
def test_create_and_len():
    p = m.Project(); p.create_job({"a": 1}); p.create_job({"a": 2}); assert len(p) == 2
    p.create_job({"a": 1}); assert len(p) == 2
def test_find_and_groupby():
    p = m.Project(); p.create_job({"k": "x", "v": 1}); p.create_job({"k": "x", "v": 2}); p.create_job({"k": "y", "v": 3})
    assert len(p.find_jobs({"k": "x"})) == 2 and sorted(p.groupby("k").keys()) == ["x", "y"]
def test_schema():
    p = m.Project(); p.create_job({"a": 1, "b": "s"}); s = p.detect_schema()
    assert s["a"] == ["int"] and s["b"] == ["str"]
