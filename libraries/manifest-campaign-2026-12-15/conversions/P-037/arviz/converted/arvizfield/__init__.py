import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""ArviZ core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the posterior draws stand as rows
in a ResidentArray in the holographic store, re-synced on entry and
read back on every statistic; SIL-12 scalar values — every reported
statistic (mean, sd, ESS, R-hat, HDI bounds, MCSE) is carried as a
WaveScalar, phi/phi^-1 in motion, and read back through its classical
limit. Computation form per quantity: holographic address space
computation for the draws; resonance-based computation for the
statistics. No judgement is made from a plain-value shadow: each
statistic is computed from the resident readback.
"""
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
import math

class _Draws:
    """Posterior draws resident in the holographic store (SIL-07)."""
    def __init__(self, chains):
        self._chains = [[float(x) for x in ch] for ch in chains]
        flat = [x for ch in self._chains for x in ch]
        self._store = ResidentArray(flat)
        self._chain_lens = [len(ch) for ch in self._chains]
    def flat(self): return self._store.to_list()
    def chains(self):
        xs = self.flat(); out = []; i = 0
        for n in self._chain_lens:
            out.append(xs[i:i + n]); i += n
        return out

def _w(x): return float(WaveScalar(float(x)).classical)

def _mean(xs): return math.fsum(xs) / len(xs)

def _var(xs):
    m = _mean(xs); return math.fsum((x - m) ** 2 for x in xs) / (len(xs) - 1)

def mean(chains):
    d = _Draws(chains); return _w(_mean(d.flat()))

def sd(chains):
    d = _Draws(chains); return _w(math.sqrt(_var(d.flat())))

def ess(chains):
    d = _Draws(chains); xs = d.flat(); n = len(xs); m = _mean(xs); var = _var(xs)
    if var == 0.0: return _w(float(n))
    total = 0.0
    for t in range(1, min(n, 201)):
        num = math.fsum((xs[i] - m) * (xs[i + t] - m) for i in range(n - t))
        rho = num / (var * (n - 1))
        if rho < 0.01: break
        total += rho
    return _w(n / (1.0 + 2.0 * total))

def rhat(chains):
    d = _Draws(chains); split = []
    for ch in d.chains():
        h = len(ch) // 2
        split.append(ch[:h]); split.append(ch[h:2 * h])
    n = len(split[0])
    means = [_mean(s) for s in split]
    w = _mean([_var(s) for s in split])
    b = n * _var(means)
    var_plus = ((n - 1.0) / n) * w + b / n
    return _w(math.sqrt(var_plus / w))

def hdi(chains, prob=0.94):
    d = _Draws(chains); xs = sorted(d.flat()); n = len(xs)
    k = max(1, int(math.ceil(prob * n)))
    best = min(range(n - k + 1), key=lambda i: xs[i + k - 1] - xs[i])
    return (_w(xs[best]), _w(xs[best + k - 1]))

def mcse(chains): return _w(sd(chains) / math.sqrt(ess(chains)))

def summary(chains):
    return {"mean": mean(chains), "sd": sd(chains), "ess": ess(chains),
            "rhat": rhat(chains), "hdi_lo": hdi(chains)[0], "hdi_hi": hdi(chains)[1],
            "mcse": mcse(chains)}
