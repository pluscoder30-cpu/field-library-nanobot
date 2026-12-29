import json
import custodianfield as cu

def flaky(state):
    state["tries"] = state.get("tries", 0) + 1
    if state["tries"] <= state["need"]:
        raise cu.CustodianError("NotConverged")

def fix(state):
    state["need"] -= 1

def boom(state): raise cu.CustodianError("Boom")

jobs = [{"name": "a", "state": {"need": 2}, "action": flaky},
        {"name": "b", "state": {}, "action": boom},
        {"name": "c", "state": {}, "action": lambda s: True}]
r = cu.run_custodian(jobs, [{"error": "NotConverged", "fix": fix}])
out = [{"log": [list(x) for x in r["log"]], "status": r["status"], "corrections": r["corrections"]}]
print(json.dumps(out, sort_keys=True))
