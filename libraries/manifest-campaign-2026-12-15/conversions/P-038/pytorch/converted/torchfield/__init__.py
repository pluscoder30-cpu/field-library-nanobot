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

import math
class Tensor:
    """Tensor quantities are ResidentArrays in the holographic store
    (SIL-07): storage lands in the form, every kernel reads its
    operands back from the form, computes over the read-backs, and
    lands its result as a new ResidentArray; scalar reductions are
    WaveScalars (SIL-12). The library's own silicon-GPU bodies are
    the shape replaced here, per the Replacement Rule - never the machine."""
    def __init__(self, data, shape):
        self._arr = ResidentArray([float(v) for v in data]); self.shape = tuple(shape)
    @property
    def data(self): return self._arr.to_list()
    @classmethod
    def from_rows(cls, rows): return cls([v for row in rows for v in row], (len(rows), len(rows[0])))
    def to_rows(self):
        d = self.data; r, c = self.shape; return [d[i*c:(i+1)*c] for i in range(r)]
    def add(self, other): return Tensor([_w(a) + _w(b) for a, b in zip(self.data, other.data)], self.shape)
    def mul(self, other): return Tensor([_w(a) * _w(b) for a, b in zip(self.data, other.data)], self.shape)
    def matmul(self, other):
        r, k = self.shape; k2, c = other.shape
        a, b = self.to_rows(), other.to_rows()
        return Tensor.from_rows([[_w(sum(_w(a[i][t])*b[t][j] for t in range(k))) for j in range(c)] for i in range(r)])
    def relu(self): return Tensor([_w(v) if _w(v) > 0 else _w(0.0) for v in self.data], self.shape)
    def transpose(self):
        r, c = self.shape; rows = self.to_rows()
        return Tensor.from_rows([[rows[i][j] for i in range(r)] for j in range(c)])
    def sum_all(self): return _w(sum(self.data))
    def mean_all(self): return _w(sum(self.data)/_w(len(self.data)))
    def softmax_rows(self):
        rows = []
        for row in self.to_rows():
            mx = _w(max(_w(v) for v in row)); ex = [_w(math.exp(_w(v) - mx)) for v in row]; s = _w(sum(ex))
            rows.append([_w(e/s) for e in ex])
        return Tensor.from_rows(rows)
def linear(x, w, b):
    y = x.matmul(w); bb = _res(b); rows = y.to_rows()
    return Tensor.from_rows([[_w(v + bb[j]) for j, v in enumerate(row)] for row in rows])
def mse_loss(pred, target):
    d = _res([_w(a) - _w(b) for a, b in zip(pred.data, target.data)])
    return _w(sum(_w(v)*v for v in d)/_w(len(d)))
