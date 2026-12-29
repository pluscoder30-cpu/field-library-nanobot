"""atomate2 core documented surface — upstream-semantics side (plain form).

Workflow construction at the documented surface: Jobs carrying an
output quantity and a priority, a Flow with named dependencies, a
dependency-first execution order (highest priority first among ready
jobs), cycle detection, and the summed carried output. The external
codes a real job drives stand outside as guest contracts; this side
states the workflow semantics in plain values.
"""
class Job:
    def __init__(self, name, priority=0, output=0.0):
        self.name = str(name); self.priority = int(priority); self.output = float(output)

class Flow:
    def __init__(self, jobs, deps=None):
        self.jobs = {j.name: j for j in jobs}
        self.deps = {k: list(v) for k, v in (deps or {}).items()}
        for j in self.jobs:
            self.deps.setdefault(j, [])
    def order(self):
        done = []; placed = set()
        while len(done) < len(self.jobs):
            ready = [n for n, ds in self.deps.items()
                     if n not in placed and all(d in placed for d in ds)]
            if not ready: raise ValueError("cycle in flow dependencies")
            ready.sort(key=lambda n: (-self.jobs[n].priority, n))
            nxt = ready[0]; done.append(nxt); placed.add(nxt)
        return done
    def total_output(self):
        return sum(self.jobs[n].output for n in self.order())

def make_chain(values):
    jobs = [Job(f"job{i}", output=v) for i, v in enumerate(values)]
    deps = {f"job{i}": ([f"job{i-1}"] if i else []) for i in range(len(values))}
    return Flow(jobs, deps)
