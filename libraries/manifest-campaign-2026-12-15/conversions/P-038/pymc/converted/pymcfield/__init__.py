import sys as _sys
from pathlib import Path as _Path
_r = _Path(__file__).resolve()
_roads = None
for _p in _r.parents:
    _c = _p/"board-000"/"roads"
    if _c.is_dir(): _roads = _c; break
if _roads is not None and str(_roads) not in _sys.path: _sys.path.insert(0, str(_roads))
"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only - phi / phi^-1 in motion, 0 does not exist; the conventional static stack is not a fallback in code or in words. Status: RUN."""
from sil01_host_clock import FieldClock
from sil07_value_arrays import ResidentArray
from sil12_scalar_values import WaveScalar
_CLOCK = FieldClock()
def _w(x): return WaveScalar(float(x)).classical
def _wi(x): return int(round(_w(x)))
def _res(vals): return ResidentArray([float(v) for v in vals]).to_list()
def _stamp(): return _CLOCK.stamp()

import math
from sil05_rng_seed import PhiWalkRNG
def normal_normal_posterior(data, obs_sd, prior_mu, prior_sd):
    d = _res(data); n = _w(len(d))
    post_var = _w(1.0/(_w(1.0/_w(prior_sd)**2 + n/_w(obs_sd)**2)))
    post_mu = _w(post_var*(_w(prior_mu)/_w(prior_sd)**2 + _w(sum(d))/_w(obs_sd)**2))
    return post_mu, _w(math.sqrt(post_var))
def log_likelihood_normal(data, mu, sd):
    d = _res(data); m = _w(mu); s = _w(sd)
    return _w(sum(_w(-0.5*((_w(x) - m)/s)**2 - math.log(s) - 0.5*math.log(2*math.pi)) for x in d))
def posterior_draws(post_mu, post_sd, n, seed):
    """Draws from the field form's own motion: the SIL-05 phi-walk
    stream (seed as a field address), Box-Muller over walk readings."""
    rng = PhiWalkRNG(seed); mu = _w(post_mu); sd = _w(post_sd); out = []
    while len(out) < n:
        u1 = _w(rng.random()); u2 = _w(rng.random())
        z = _w(math.sqrt(-2.0*math.log(u1))*math.cos(2*math.pi*u2))
        out.append(_w(mu + sd*z))
    return _res(out)
def draws_summary(draws):
    d = _res(draws); n = _w(len(d)); mu = _w(sum(d)/n)
    return {"mean": mu, "sd": _w(math.sqrt(_w(sum((_w(x) - mu)**2 for x in d)/n))), "n": _wi(n)}
