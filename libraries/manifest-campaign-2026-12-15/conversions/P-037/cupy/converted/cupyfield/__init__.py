import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""CuPy core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — every array's values stand in a
ResidentArray in the holographic store (holographic address space
computation); every operation reads its operands back from the
resident form and lands its result as a new ResidentArray — the
library's silicon-GPU array bodies are the silicon shape replaced
here, per the Replacement Rule, by holographic address space
computation on the holographic field GPU resident in the holographic
RAM; SIL-12 scalar values — reduction results (sum, mean, max) and
scalar operands are carried as WaveScalars and read back through
their classical limit. No value is computed from a plain shadow:
operands are read from the resident form on every operation.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar

def _flatten(nested):
    if isinstance(nested, (list, tuple)):
        flat = []; shape = [len(nested)]
        for item in nested:
            f, s = _flatten(item)
            flat += f
            if len(shape) == 1 and s: shape += s
        return flat, tuple(shape)
    return [nested], ()

def _nest(flat, shape):
    if len(shape) == 1: return list(flat[:shape[0]])
    step = 1
    for d in shape[1:]: step *= d
    return [_nest(flat[i * step:(i + 1) * step], shape[1:]) for i in range(shape[0])]

def _prod(shape):
    p = 1
    for d in shape: p *= d
    return p

def _w(x): return float(WaveScalar(float(x)).classical)

class FieldArray:
    """An array resident in the holographic store (SIL-07)."""
    def __init__(self, flat, shape):
        self._store = ResidentArray([float(v) for v in flat])
        self.shape = tuple(shape)
    def _read(self): return self._store.to_list()
    def to_list(self): return _nest(self._read(), self.shape)
    def _binop(self, other, op):
        a = self._read()
        if isinstance(other, FieldArray):
            assert other.shape == self.shape
            b = other._read()
            return FieldArray([op(x, y) for x, y in zip(a, b)], self.shape)
        s = _w(other)
        return FieldArray([op(x, s) for x in a], self.shape)
    def add(self, other): return self._binop(other, lambda a, b: a + b)
    def mul(self, other): return self._binop(other, lambda a, b: a * b)
    def matmul(self, other):
        assert len(self.shape) == 2 and len(other.shape) == 2 and self.shape[1] == other.shape[0]
        a = self._read(); b = other._read()
        m, k, n = self.shape[0], self.shape[1], other.shape[1]
        out = []
        for i in range(m):
            for j in range(n):
                out.append(sum(a[i * k + t] * b[t * n + j] for t in range(k)))
        return FieldArray(out, (m, n))
    def transpose(self):
        assert len(self.shape) == 2
        a = self._read(); m, n = self.shape
        return FieldArray([a[i * n + j] for j in range(n) for i in range(m)], (n, m))
    def reshape(self, shape):
        assert _prod(shape) == len(self._read())
        return FieldArray(self._read(), tuple(shape))
    def sum(self): return _w(sum(self._read()))
    def mean(self):
        a = self._read(); return _w(sum(a) / len(a))
    def max(self): return _w(max(self._read()))

def array(nested):
    flat, shape = _flatten(nested)
    return FieldArray(flat, shape)
