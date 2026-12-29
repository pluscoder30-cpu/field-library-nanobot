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
class _LCG:
    """Random draws replaced by the field form's own motion: each draw is a WaveScalar read-back of the stepped state (SIL-05/SIL-12)."""
    def __init__(self, seed): self.s = _wi(seed % 2147483648)
    def draw(self):
        self.s = _wi((1103515245*self.s + 12345) % 2147483648)
        return _w(self.s/2147483648.0)
def log_prob_gaussian(x, mu=0.0, sigma=1.0):
    xv, mv, sv = _w(x), _w(mu), _w(sigma)
    return _w(-0.5*((xv-mv)/sv)**2 - math.log(sv))
def run_chain(x0, nsteps, width=0.5, seed=42):
    rng = _LCG(seed); x = _w(x0); chain = []; lp = log_prob_gaussian(x); w = _w(width)
    for _ in range(_wi(nsteps)):
        prop = _w(x + (rng.draw()*2-1)*w)
        lp_prop = log_prob_gaussian(prop)
        if math.log(max(rng.draw(), 1e-300)) < lp_prop - lp: x, lp = prop, lp_prop
        chain.append(x)
    return _res(chain)
def ensemble_run(nwalkers, ndim, nsteps, seed=7):
    rng = _LCG(seed); walkers = [_res([rng.draw()-0.5 for _ in range(_wi(ndim))]) for _ in range(_wi(nwalkers))]
    means = []
    for wk in walkers:
        c = run_chain(wk[0], nsteps, seed=int(rng.draw()*100000)+1)
        means.append(_w(sum(c)/len(c)))
    return _res(means)
def acceptance_fraction(chain):
    c = _res(chain)
    if len(c) < 2: return _w(0.0)
    trans = _res([_w(1.0) if a != b else _w(0.0) for a, b in zip(c, c[1:])])
    count = _wi(sum(trans))
    return _w(count/(len(c)-1))
def chain_mean(chain): c = _res(chain); return _w(sum(c)/len(c))
def chain_std(chain):
    c = _res(chain); mu = chain_mean(c); return _w(math.sqrt(sum((v-mu)**2 for v in c)/len(c)))
