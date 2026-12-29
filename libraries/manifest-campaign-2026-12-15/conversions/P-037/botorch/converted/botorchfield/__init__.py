import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""BoTorch core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-07 value arrays — the candidate posterior
quantities and the acquisition values stand as rows in ResidentArrays
in the holographic store; candidate selection is judged from the
resident readback of acquisition values; SIL-12 scalar values —
posterior means, standard deviations, the incumbent best and every
acquisition value are carried as WaveScalars and read back through
their classical limit; SIL-08 compiled bodies — the Gaussian-process
model body a caller fits stands at its label as a guest contract:
this conversion carries the acquisition surface over given posterior
quantities, and no model body is claimed converted. Computation
forms: holographic address space computation for the candidate and
acquisition rows; resonance-based computation for the scalars.
"""
from sil07_value_arrays import ResidentArray
from sil08_compiled_bodies import name_compiled_body
from sil12_scalar_values import WaveScalar
import math

MODEL_BODY = name_compiled_body("botorch", "Gaussian-process model body (guest contract)")

def _w(x): return float(WaveScalar(float(x)).classical)

def norm_pdf(x): return _w(math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi))

def norm_cdf(x): return _w(0.5 * (1.0 + math.erf(x / math.sqrt(2.0))))

def expected_improvement(mu, sigma, best_f, xi=0.0):
    mu, sigma, best_f, xi = _w(mu), _w(sigma), _w(best_f), _w(xi)
    imp = mu - best_f - xi
    if sigma <= 0.0: return _w(max(imp, 0.0))
    z = imp / sigma
    return _w(imp * norm_cdf(z) + sigma * norm_pdf(z))

def probability_of_improvement(mu, sigma, best_f, xi=0.0):
    mu, sigma, best_f, xi = _w(mu), _w(sigma), _w(best_f), _w(xi)
    if sigma <= 0.0: return _w(1.0 if mu > best_f + xi else 0.0)
    return _w(norm_cdf((mu - best_f - xi) / sigma))

def upper_confidence_bound(mu, sigma, beta=2.0):
    return _w(_w(mu) + math.sqrt(_w(beta)) * _w(sigma))

_ACQ = {"ei": expected_improvement, "pi": probability_of_improvement}

def acquisition_values(candidates, best_f, acq="ei", **kw):
    cand = ResidentArray([float(v) for c in candidates for v in c])
    flat = cand.to_list()
    pairs = [(flat[i], flat[i + 1]) for i in range(0, len(flat), 2)]
    vals = []
    for mu, sigma in pairs:
        if acq == "ucb": vals.append(upper_confidence_bound(mu, sigma, **kw))
        else: vals.append(_ACQ[acq](mu, sigma, best_f, **kw))
    store = ResidentArray(vals)
    return store.to_list()

def select_candidate(candidates, best_f, acq="ei", **kw):
    vals = acquisition_values(candidates, best_f, acq, **kw)
    return max(range(len(vals)), key=lambda i: vals[i])
