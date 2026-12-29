"""Optuna core documented surface — upstream-semantics side (plain form).

Hyperparameter optimisation at the documented surface: a study holds
trials, suggestions come from a plain seeded RNG, the best trial is
the plain minimum, and a median pruner judges a trial against the
median of completed values. Plain values throughout.
"""
import random, statistics

class Trial:
    def __init__(self, number, params, value=None):
        self.number = number; self.params = dict(params); self.value = value

class Study:
    def __init__(self, seed=42):
        self._rng = random.Random(seed); self.trials = []
    def suggest_float(self, name, low, high):
        return low + (high - low) * self._rng.random()
    def enqueue(self, params, value):
        t = Trial(len(self.trials), params, float(value)); self.trials.append(t); return t
    def tell(self, trial, value):
        trial.value = float(value)
    @property
    def best_trial(self):
        done = [t for t in self.trials if t.value is not None]
        return min(done, key=lambda t: t.value)
    @property
    def best_value(self): return self.best_trial.value

def median_prune(values, value):
    if not values: return False
    return value > statistics.median(values)
