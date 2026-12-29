import atomate2field as at

def test_chain_order_and_total():
    f = at.make_chain([1.0, 2.0, 3.0])
    assert f.order() == ["job0", "job1", "job2"]
    assert f.total_output() == 6.0

def test_priority_among_ready():
    jobs = [at.Job("prep", priority=1, output=1.0), at.Job("main", priority=9, output=2.0),
            at.Job("post", priority=5, output=4.0)]
    f = at.Flow(jobs, {"post": ["prep", "main"]})
    assert f.order() == ["main", "prep", "post"]
    assert f.total_output() == 7.0

def test_dependency_beats_priority():
    jobs = [at.Job("a", priority=100, output=1.0), at.Job("b", priority=1, output=1.0)]
    f = at.Flow(jobs, {"a": ["b"]})
    assert f.order() == ["b", "a"]

def test_cycle_raises():
    jobs = [at.Job("x"), at.Job("y")]
    f = at.Flow(jobs, {"x": ["y"], "y": ["x"]})
    try:
        f.order(); assert False
    except ValueError:
        pass

def test_job_quantities():
    j = at.Job("j", priority=7, output=2.5)
    assert j.priority == 7 and j.output == 2.5

def test_empty_flow():
    f = at.Flow([])
    assert f.order() == [] and f.total_output() == 0.0
