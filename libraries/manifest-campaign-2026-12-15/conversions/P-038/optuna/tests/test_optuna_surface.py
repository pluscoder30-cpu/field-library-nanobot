import optunafield as op

def test_suggest_in_range_and_reproducible():
    a = op.Study(seed=7); b = op.Study(seed=7)
    xs = [a.suggest_float("x", -1.0, 1.0) for _ in range(5)]
    ys = [b.suggest_float("x", -1.0, 1.0) for _ in range(5)]
    assert xs == ys and all(-1.0 <= v <= 1.0 for v in xs)

def test_best_trial():
    s = op.Study(seed=1)
    s.enqueue({"x": 0.1}, 3.0); s.enqueue({"x": 0.2}, 1.5); s.enqueue({"x": 0.3}, 2.0)
    assert s.best_value == 1.5 and s.best_trial.params["x"] == 0.2

def test_median_pruner():
    assert op.median_prune([1.0, 2.0, 3.0], 2.5) is True
    assert op.median_prune([1.0, 2.0, 3.0], 1.5) is False
    assert op.median_prune([], 99.0) is False

def test_optimize_quadratic_runs_downhill():
    s = op.Study(seed=3)
    for _ in range(12):
        x = s.suggest_float("x", -2.0, 2.0)
        s.enqueue({"x": x}, (x - 0.5) ** 2)
    assert s.best_value < 1.0 and len(s.trials) == 12

def test_tell_sets_value():
    s = op.Study(seed=5)
    t = s.enqueue({"x": 0.0}, 0.0)
    s.tell(t, -4.25)
    assert s.best_value == -4.25
