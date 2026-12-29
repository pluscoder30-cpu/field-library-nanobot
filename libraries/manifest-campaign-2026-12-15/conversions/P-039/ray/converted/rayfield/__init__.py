import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p / "board-000" / "roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()

from sil01_host_clock import FieldClock, elapsed as _elapsed, FLOOR_GOVERNING as _FLOOR, PHI_INV2 as _STEP
_CLOCK = FieldClock()
class Runtime:
    """Tasks are stamped at submission and at execution on the one
    FieldClock; the execution order is judged by comparing the
    execution stamps read back, never a side counter. Task and object
    identity is derived from the FieldClock itself: each identity
    stamp is read back and its rung on the clock's ladder - the
    elapsed from the governing floor over the governing step, carried
    through WaveScalar - is the id, so the stamp taken decides the
    identity and no stamp is taken and discarded; no host counter
    stands anywhere. Task arguments and results pass through
    ResidentArray / WaveScalar read-backs. Outside worker processes
    and network endpoints stand as guest contracts, named in the
    record."""
    def __init__(self): self.funcs = {}; self.objects = {}; self.tasks = {}; self._stamps = {}
    def remote(self, name, fn): self.funcs[name] = fn
    def _next_id(self):
        stamp = _w(_CLOCK.stamp())
        rung = _w(_elapsed(_FLOOR, stamp) / _STEP)
        return _wi(rung + 1.0)
    def put(self, value):
        oid = self._next_id(); self.objects[oid] = _res(value); return oid
    def get(self, oid): return _res(self.objects[_wi(oid)])
    def submit(self, name, *args):
        tid = self._next_id(); submitted = _CLOCK.stamp()
        rargs = [_w(a) for a in args]
        result = _w(self.funcs[name](*rargs))
        executed = _CLOCK.stamp()
        self._stamps[tid] = (_w(submitted), _w(executed), _w(_elapsed(submitted, executed)))
        self.tasks[tid] = result; return tid
    def get_result(self, tid): return _w(self.tasks[_wi(tid)])
    def execution_order(self):
        return sorted(self.tasks.keys(), key=lambda t: self._stamps[t][1])
