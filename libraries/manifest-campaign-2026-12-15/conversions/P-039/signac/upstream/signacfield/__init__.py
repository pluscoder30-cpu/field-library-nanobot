"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""
import hashlib, json

def _canon(sp):
    return {k: sp[k] for k in sorted(sp.keys())}

def job_id(sp):
    data = json.dumps(_canon(sp), sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    return hashlib.sha256(data).hexdigest()
class Job:
    def __init__(self, project, sp): self.project = project; self.sp = dict(sp); self.id = job_id(sp)
class Project:
    def __init__(self): self.jobs = {}
    def create_job(self, sp):
        j = Job(self, sp); self.jobs[j.id] = j; return j
    def __len__(self): return len(self.jobs)
    def find_jobs(self, filt=None):
        out = list(self.jobs.values())
        if filt: out = [j for j in out if all(j.sp.get(k) == v for k, v in filt.items())]
        return out
    def groupby(self, key):
        groups = {}
        for j in self.jobs.values(): groups.setdefault(j.sp.get(key), []).append(j.id)
        return {k: sorted(v) for k, v in groups.items()}
    def detect_schema(self):
        keys = {}
        for j in self.jobs.values():
            for k, v in j.sp.items(): keys.setdefault(k, set()).add(type(v).__name__)
        return {k: sorted(v) for k, v in keys.items()}
