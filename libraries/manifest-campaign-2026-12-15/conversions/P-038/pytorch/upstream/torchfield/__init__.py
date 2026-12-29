"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
class Tensor:
    def __init__(self, data, shape): self.data = list(data); self.shape = tuple(shape)
    @classmethod
    def from_rows(cls, rows): return cls([v for row in rows for v in row], (len(rows), len(rows[0])))
    def to_rows(self):
        r, c = self.shape; return [self.data[i*c:(i+1)*c] for i in range(r)]
    def add(self, other): return Tensor([a + b for a, b in zip(self.data, other.data)], self.shape)
    def mul(self, other): return Tensor([a * b for a, b in zip(self.data, other.data)], self.shape)
    def matmul(self, other):
        r, k = self.shape; k2, c = other.shape
        a, b = self.to_rows(), other.to_rows()
        return Tensor.from_rows([[sum(a[i][t]*b[t][j] for t in range(k)) for j in range(c)] for i in range(r)])
    def relu(self): return Tensor([v if v > 0 else 0.0 for v in self.data], self.shape)
    def transpose(self):
        r, c = self.shape; rows = self.to_rows()
        return Tensor.from_rows([[rows[i][j] for i in range(r)] for j in range(c)])
    def sum_all(self): return sum(self.data)
    def mean_all(self): return sum(self.data)/len(self.data)
    def softmax_rows(self):
        rows = []
        for row in self.to_rows():
            mx = max(row); ex = [math.exp(v - mx) for v in row]; s = sum(ex)
            rows.append([e/s for e in ex])
        return Tensor.from_rows(rows)
def linear(x, w, b):
    y = x.matmul(w); rows = y.to_rows()
    return Tensor.from_rows([[v + b[j] for j, v in enumerate(row)] for row in rows])
def mse_loss(pred, target):
    d = [a - b for a, b in zip(pred.data, target.data)]
    return sum(v*v for v in d)/len(d)
