import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Optuna core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-05 RNG / seed forms — suggestions are drawn from
the phi-walk stream (PhiWalkRNG): the seed becomes a field address
and each suggestion is read off the walk, in motion; SIL-12 scalar
values — trial objective values stand as WaveScalars, and the
best-trial and pruner judgements are decided over the WaveScalar
readbacks; SIL-01 host clock — each trial is stamped with a
FieldClock reading, and trial ordering judgements compare the
readings actually read. Outside storage backends and dashboards stand
as guest contracts, named in the record.
"""
from sil05_rng_seed import PhiWalkRNG
from sil12_scalar_values import WaveScalar
from sil01_host_clock import FieldClock
import statistics

class Trial:
    def __init__(self, number, params, value=None, stamp=None):
        self.number = number; self.params = dict(params)
        self._value = WaveScalar(float(value)) if value is not None else None
        self.stamp = stamp
    @property
    def value(self):
        return None if self._value is None else float(self._value.classical)
    @value.setter
    def value(self, v):
        self._value = WaveScalar(float(v))

class Study:
    def __init__(self, seed=42):
        self._rng = PhiWalkRNG(seed); self._clock = FieldClock(); self.trials = []
    def suggest_float(self, name, low, high):
        unit = self._rng.random()
        return float(WaveScalar(low + (high - low) * unit).classical)
    def enqueue(self, params, value):
        t = Trial(len(self.trials), params, float(value), stamp=self._clock.now())
        self.trials.append(t); return t
    def tell(self, trial, value):
        trial.value = float(value)
    @property
    def best_trial(self):
        done = [t for t in self.trials if t.value is not None]
        return min(done, key=lambda t: float(t._value.classical))
    @property
    def best_value(self): return self.best_trial.value
    def stamps_increasing(self):
        stamps = [t.stamp for t in self.trials if t.stamp is not None]
        return all(b > a for a, b in zip(stamps, stamps[1:]))

def median_prune(values, value):
    if not values: return False
    med = float(WaveScalar(statistics.median([float(WaveScalar(v).classical) for v in values])).classical)
    return float(WaveScalar(float(value)).classical) > med
