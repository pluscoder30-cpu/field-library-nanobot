"""Meep core documented surface — upstream-semantics side (plain form).

Electromagnetic wave propagation at the documented surface: a 1-D
FDTD grid (Ez / Hy) advanced by the Yee update with a soft Gaussian
source, on plain lists. The incoming/test side is the simulated side,
named in those terms.
"""
import math

class Grid1D:
    def __init__(self, n=200, courant=0.5):
        self.n = n; self.s = float(courant)
        self.ez = [0.0] * n; self.hy = [0.0] * n
    def step(self, t):
        s = self.s
        for i in range(self.n - 1):
            self.hy[i] += s * (self.ez[i + 1] - self.ez[i])
        for i in range(1, self.n):
            self.ez[i] += s * (self.hy[i] - self.hy[i - 1])
        self.ez[self.n // 4] += math.exp(-((t - 30.0) ** 2) / 100.0)
    def run(self, steps):
        for t in range(steps): self.step(t)
        return list(self.ez)
    def max_field(self): return max(abs(v) for v in self.ez)
    def field_energy(self): return sum(v * v for v in self.ez)
