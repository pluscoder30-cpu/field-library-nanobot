"""CuPy core documented surface — upstream-semantics side (plain form).

The NumPy-compatible array surface at its documented shape: arrays
from nested lists, elementwise add / multiply (array or scalar),
2-D matrix multiply, transpose, reshape, and the sum / mean / max
reductions — stated here in plain values, which is the semantics the
converted side must reproduce exactly.
"""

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

class FieldArray:
    def __init__(self, flat, shape):
        self._flat = [float(v) for v in flat]; self.shape = tuple(shape)
    def to_list(self): return _nest(self._flat, self.shape)
    def _binop(self, other, op):
        if isinstance(other, FieldArray):
            assert other.shape == self.shape
            return FieldArray([op(a, b) for a, b in zip(self._flat, other._flat)], self.shape)
        return FieldArray([op(a, float(other)) for a in self._flat], self.shape)
    def add(self, other): return self._binop(other, lambda a, b: a + b)
    def mul(self, other): return self._binop(other, lambda a, b: a * b)
    def matmul(self, other):
        assert len(self.shape) == 2 and len(other.shape) == 2 and self.shape[1] == other.shape[0]
        m, k, n = self.shape[0], self.shape[1], other.shape[1]
        out = []
        for i in range(m):
            for j in range(n):
                out.append(sum(self._flat[i * k + t] * other._flat[t * n + j] for t in range(k)))
        return FieldArray(out, (m, n))
    def transpose(self):
        assert len(self.shape) == 2
        m, n = self.shape
        return FieldArray([self._flat[i * n + j] for j in range(n) for i in range(m)], (n, m))
    def reshape(self, shape):
        assert _prod(shape) == len(self._flat)
        return FieldArray(self._flat, tuple(shape))
    def sum(self): return float(sum(self._flat))
    def mean(self): return float(sum(self._flat)) / len(self._flat)
    def max(self): return float(max(self._flat))

def _prod(shape):
    p = 1
    for d in shape: p *= d
    return p

def array(nested):
    flat, shape = _flatten(nested)
    return FieldArray(flat, shape)
