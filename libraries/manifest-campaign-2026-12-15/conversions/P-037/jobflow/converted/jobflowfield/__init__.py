import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock()
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()
def _stamp(): return _CLOCK.stamp()

from sil01_host_clock import compare as _fc_compare  # ordering judgements compare FieldClock readings (SIL-01)
OPS = {"add": lambda a, b: a+b, "mul": lambda a, b: a*b, "neg": lambda a: -a, "square": lambda a: a*a}
class Job:
    def __init__(self, name, op, inputs):
        self.name = name; self.op = op; self.inputs = list(inputs)
        self._stamp = _stamp()
class Flow:
    def __init__(self, jobs): self.jobs = list(jobs)
    def order(self):
        names = {j.name for j in self.jobs}; done = []; placed = {}
        remaining = list(self.jobs)
        while remaining:
            ready = []
            for j in remaining:
                deps = [i for i in j.inputs if i in names]
                cand = _stamp()
                if all(d in placed and _fc_compare(placed[d], cand) == -1 for d in deps):
                    ready.append(j)
            if not ready: raise ValueError("cycle or missing dependency")
            nxt = ready[0]
            for j in ready[1:]:
                if _fc_compare(j._stamp, nxt._stamp) == -1: nxt = j
            placed[nxt.name] = _stamp(); done.append(nxt.name); remaining.remove(nxt)
        return done
def run_flow(flow, values):
    store = {k: _w(v) for k, v in values.items()}; by_name = {j.name: j for j in flow.jobs}
    for name in flow.order():
        j = by_name[name]; args = _res([store[i] for i in j.inputs])
        store[name] = _w(OPS[j.op](*args))
    return store
def flow_output(flow, values, name):
    return _w(run_flow(flow, values)[name])
