import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""atomate2 core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the dependency graph stands as
rows in a ResidentArray (job index, prerequisite index) in the
holographic store, re-synced on construction and read back on every
ordering judgement; job outputs stand as a ResidentArray and the flow
total is read from that readback; SIL-12 scalar values — priorities
and outputs are carried as WaveScalars and read back through their
classical limit; SIL-09 network/host I/O — the external codes and
execution engines a job drives (materials codes, remote executors)
stand outside as guest contracts, named, never claimed converted.
Computation forms: holographic address space computation for the
graph and the carried outputs; resonance-based computation for
priorities.
"""
from sil07_value_arrays import ResidentArray
from sil09_network_io import GuestContract, split_dependencies
from sil12_scalar_values import WaveScalar

GUEST_ENDPOINTS = split_dependencies(
    ["atomate2-workflows"], endpoints=[GuestContract("materials-code-driver", "guest contract"),
                                       GuestContract("remote-executor", "guest contract")])

class Job:
    def __init__(self, name, priority=0, output=0.0):
        self.name = str(name)
        self._priority = WaveScalar(int(priority))
        self._output = WaveScalar(float(output))
    @property
    def priority(self): return int(self._priority.classical)
    @property
    def output(self): return float(self._output.classical)

class Flow:
    """Dependency rows resident (SIL-07); ordering judged from the readback."""
    def __init__(self, jobs, deps=None):
        self.jobs = {j.name: j for j in jobs}
        self._names = sorted(self.jobs)
        self._idx = {n: i for i, n in enumerate(self._names)}
        deps = deps or {}
        rows = []
        for n in self._names:
            for d in deps.get(n, []):
                rows.append((float(self._idx[n]), float(self._idx[d])))
        self._edges = ResidentArray([v for r in rows for v in r])
        self._outputs = ResidentArray([float(self.jobs[n].output) for n in self._names])
    def _read_edges(self):
        flat = self._edges.to_list()
        return [(int(flat[i]), int(flat[i + 1])) for i in range(0, len(flat), 2)]
    def order(self):
        edges = self._read_edges()
        prereq = {i: set() for i in range(len(self._names))}
        for a, b in edges: prereq[a].add(b)
        placed = set(); done = []
        while len(done) < len(self._names):
            ready = [i for i in range(len(self._names))
                     if i not in placed and prereq[i] <= placed]
            if not ready: raise ValueError("cycle in flow dependencies")
            ready.sort(key=lambda i: (-self.jobs[self._names[i]].priority, self._names[i]))
            nxt = ready[0]; done.append(self._names[nxt]); placed.add(nxt)
        return done
    def total_output(self):
        vals = self._outputs.to_list()
        return float(WaveScalar(sum(vals[i] for i in (self._idx[n] for n in self.order()))).classical)

def make_chain(values):
    jobs = [Job(f"job{i}", output=v) for i, v in enumerate(values)]
    deps = {f"job{i}": ([f"job{i-1}"] if i else []) for i in range(len(values))}
    return Flow(jobs, deps)
