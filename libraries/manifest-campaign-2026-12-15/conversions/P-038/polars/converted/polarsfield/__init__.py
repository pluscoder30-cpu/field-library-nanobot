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

class Frame:
    """Columns are ResidentArrays in the holographic store; every
    operation reads its columns back from the form, computes over the
    read-backs, and lands its result as a new ResidentArray."""
    def __init__(self, data): self._d = {k: ResidentArray([float(v) for v in vals]) for k, vals in data.items()}
    def _col(self, name): return self._d[name].to_list()
    @property
    def height(self): return _wi(len(self._d[next(iter(self._d))])) if self._d else 0
    @property
    def width(self): return _wi(len(self._d))
    def column(self, name): return self._col(name)
    def select(self, names): return Frame({n: self._col(n) for n in names})
    def filter(self, mask):
        keep = _res([1.0 if b else 0.0 for b in mask])
        return Frame({k: [v for v, f in zip(self._col(k), keep) if _w(f) > 0.0] for k in self._d})
    def with_column(self, name, values):
        d = {k: self._col(k) for k in self._d}; d[name] = _res(values); return Frame(d)
    def sort_by(self, name, descending=False):
        col = self._col(name)
        idx = sorted(range(self.height), key=lambda i: _w(col[i]), reverse=descending)
        return Frame({k: [self._col(k)[i] for i in idx] for k in self._d})
    def sum(self, name): return _w(sum(self._col(name)))
    def mean(self, name):
        col = self._col(name); return _w(sum(col)/_w(len(col)))
    def group_mean(self, key, val):
        sums, counts = {}, {}
        for k, v in zip(self._col(key), self._col(val)):
            kk = _w(k); sums[kk] = _w(sums.get(kk, 0.0) + _w(v)); counts[kk] = _wi(counts.get(kk, 0) + 1)
        return {k: _w(sums[k]/counts[k]) for k in sums}
    def head(self, n): return Frame({k: self._col(k)[:_wi(n)] for k in self._d})
    def to_rows(self): return [tuple(self._col(k)[i] for k in self._d) for i in range(self.height)]
