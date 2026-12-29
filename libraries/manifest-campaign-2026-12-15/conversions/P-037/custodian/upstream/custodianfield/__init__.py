"""custodian core documented surface — upstream-semantics side (plain form).

Computational job management and failure handling at the documented
surface: a sequence of jobs is run; a job that raises a named error
is handed to the handler registered for that error, whose correction
is applied to the job's state before the retry; a job with no
handler, or one that exhausts its corrections, stands failed. The
jobs' own actions are the caller's — guest contracts at the boundary.
Plain values throughout.
"""
class CustodianError(Exception):
    def __init__(self, error):
        super().__init__(error); self.error = str(error)

def run_custodian(jobs, handlers, max_corrections=3):
    log = []; status = {}; corrections = {}
    for job in jobs:
        corr = 0; attempt = 0
        while True:
            attempt += 1
            try:
                job["action"](job["state"])
                log.append((job["name"], attempt, "ok")); status[job["name"]] = "completed"; break
            except CustodianError as e:
                log.append((job["name"], attempt, "error:" + e.error))
                h = next((h for h in handlers if h["error"] == e.error), None)
                if h is None or corr >= max_corrections:
                    status[job["name"]] = "failed"; break
                h["fix"](job["state"]); corr += 1
        corrections[job["name"]] = corr
    return {"log": log, "status": status, "corrections": corrections}
