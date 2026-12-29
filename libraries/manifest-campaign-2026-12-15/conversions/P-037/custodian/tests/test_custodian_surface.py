import custodianfield as cu

def _flaky(state):
    state["tries"] = state.get("tries", 0) + 1
    if state["tries"] <= state["need"]:
        raise cu.CustodianError("NotConverged")

def _fix(state):
    state["need"] -= 1

def test_flaky_job_completes_after_correction():
    job = {"name": "vasp1", "state": {"need": 2}, "action": _flaky}
    r = cu.run_custodian([job], [{"error": "NotConverged", "fix": _fix}])
    assert r["status"] == {"vasp1": "completed"}
    assert r["corrections"] == {"vasp1": 1}
    assert r["log"] == [("vasp1", 1, "error:NotConverged"), ("vasp1", 2, "ok")]

def test_unhandled_error_fails():
    def boom(state): raise cu.CustodianError("Boom")
    r = cu.run_custodian([{"name": "j", "state": {}, "action": boom}], [])
    assert r["status"] == {"j": "failed"} and r["corrections"] == {"j": 0}

def test_correction_limit():
    def always(state): raise cu.CustodianError("NotConverged")
    job = {"name": "j", "state": {"need": 99}, "action": always}
    r = cu.run_custodian([job], [{"error": "NotConverged", "fix": _fix}], max_corrections=2)
    assert r["status"] == {"j": "failed"} and r["corrections"] == {"j": 2}
    assert len(r["log"]) == 3

def test_clean_job_no_corrections():
    job = {"name": "ok", "state": {}, "action": lambda s: True}
    r = cu.run_custodian([job], [])
    assert r["status"] == {"ok": "completed"} and r["log"] == [("ok", 1, "ok")]
