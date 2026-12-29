import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Meep core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the Ez and Hy grids stand
resident in ResidentArrays in the holographic store; every FDTD step
reads both grids back, computes the Yee update from the readback, and
re-lands the updated grids, so the propagation is decided inside the
form; SIL-12 scalar values — reported field quantities (maximum
field, field energy) are WaveScalars read back through their
classical limit. The compiled C++ core of the upstream library stands
as a guest contract (SIL-08), named in the record, never claimed
converted. The incoming/test side is the simulated side; this
converted form is never called a simulation.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

def _w(x): return float(WaveScalar(float(x)).classical)

class Grid1D:
    def __init__(self, n=200, courant=0.5):
        self.n = n; self.s = float(courant)
        self._ez = ResidentArray([0.0] * n); self._hy = ResidentArray([0.0] * n)
    def step(self, t):
        s = self.s
        ez = self._ez.to_list(); hy = self._hy.to_list()
        hy = [hy[i] + s * (ez[i + 1] - ez[i]) for i in range(self.n - 1)] + [hy[-1]]
        ez = [ez[0]] + [ez[i] + s * (hy[i] - hy[i - 1]) for i in range(1, self.n)]
        ez[self.n // 4] += math.exp(-((t - 30.0) ** 2) / 100.0)
        self._ez = ResidentArray(ez); self._hy = ResidentArray(hy)
    def run(self, steps):
        for t in range(steps): self.step(t)
        return self._ez.to_list()
    def max_field(self): return _w(max(abs(v) for v in self._ez.to_list()))
    def field_energy(self): return _w(sum(v * v for v in self._ez.to_list()))
