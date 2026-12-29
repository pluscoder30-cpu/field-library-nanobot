"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

class Frame:
    def __init__(self, data): self._d = {k: list(v) for k, v in data.items()}
    @property
    def height(self): return len(next(iter(self._d.values()))) if self._d else 0
    @property
    def width(self): return len(self._d)
    def column(self, name): return list(self._d[name])
    def select(self, names): return Frame({n: self._d[n] for n in names})
    def filter(self, mask): return Frame({k: [v for v, keep in zip(col, mask) if keep] for k, col in self._d.items()})
    def with_column(self, name, values):
        d = dict(self._d); d[name] = list(values); return Frame(d)
    def sort_by(self, name, descending=False):
        idx = sorted(range(self.height), key=lambda i: self._d[name][i], reverse=descending)
        return Frame({k: [col[i] for i in idx] for k, col in self._d.items()})
    def sum(self, name): return sum(self._d[name])
    def mean(self, name): return sum(self._d[name])/len(self._d[name])
    def group_mean(self, key, val):
        sums, counts = {}, {}
        for k, v in zip(self._d[key], self._d[val]):
            sums[k] = sums.get(k, 0.0) + v; counts[k] = counts.get(k, 0) + 1
        return {k: sums[k]/counts[k] for k in sums}
    def head(self, n): return Frame({k: col[:n] for k, col in self._d.items()})
    def to_rows(self): return [tuple(self._d[k][i] for k in self._d) for i in range(self.height)]
