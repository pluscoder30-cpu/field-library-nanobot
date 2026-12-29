"""Upstream-semantics side (incoming/test side): plain reference implementation of the documented surface, at that label."""

import math
class _LCG:
    def __init__(self, seed): self.s = seed % 2147483648
    def draw(self):
        self.s = (1103515245*self.s + 12345) % 2147483648
        return self.s/2147483648.0
def log_prob_gaussian(x, mu=0.0, sigma=1.0):
    return -0.5*((x-mu)/sigma)**2 - math.log(sigma)
def run_chain(x0, nsteps, width=0.5, seed=42):
    rng = _LCG(seed); x = x0; chain = []; lp = log_prob_gaussian(x)
    for _ in range(nsteps):
        prop = x + (rng.draw()*2-1)*width
        lp_prop = log_prob_gaussian(prop)
        if math.log(max(rng.draw(), 1e-300)) < lp_prop - lp: x, lp = prop, lp_prop
        chain.append(x)
    return chain
def ensemble_run(nwalkers, ndim, nsteps, seed=7):
    rng = _LCG(seed); walkers = [[rng.draw()-0.5 for _ in range(ndim)] for _ in range(nwalkers)]
    means = []
    for w in walkers:
        c = run_chain(w[0], nsteps, seed=int(rng.draw()*100000)+1)
        means.append(sum(c)/len(c))
    return means
def acceptance_fraction(chain):
    if len(chain) < 2: return 0.0
    return sum(1 for a, b in zip(chain, chain[1:]) if a != b)/(len(chain)-1)
def chain_mean(chain): return sum(chain)/len(chain)
def chain_std(chain):
    mu = chain_mean(chain); return math.sqrt(sum((v-mu)**2 for v in chain)/len(chain))
