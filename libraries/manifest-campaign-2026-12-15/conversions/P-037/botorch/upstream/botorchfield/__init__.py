"""BoTorch core documented surface — upstream-semantics side (plain form).

Bayesian optimisation at the documented surface: the closed-form
acquisition functions (expected improvement, probability of
improvement, upper confidence bound) over posterior mean / standard
deviation quantities, and candidate selection by maximum acquisition.
Plain values throughout.
"""
import math

def norm_pdf(x): return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)

def norm_cdf(x): return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

def expected_improvement(mu, sigma, best_f, xi=0.0):
    imp = float(mu) - float(best_f) - float(xi)
    if sigma <= 0.0: return max(imp, 0.0)
    z = imp / sigma
    return imp * norm_cdf(z) + sigma * norm_pdf(z)

def probability_of_improvement(mu, sigma, best_f, xi=0.0):
    if sigma <= 0.0: return 1.0 if mu > best_f + xi else 0.0
    return norm_cdf((mu - best_f - xi) / sigma)

def upper_confidence_bound(mu, sigma, beta=2.0):
    return float(mu) + math.sqrt(float(beta)) * float(sigma)

_ACQ = {"ei": expected_improvement, "pi": probability_of_improvement}

def acquisition_values(candidates, best_f, acq="ei", **kw):
    out = []
    for mu, sigma in candidates:
        if acq == "ucb": out.append(upper_confidence_bound(mu, sigma, **kw))
        else: out.append(_ACQ[acq](mu, sigma, best_f, **kw))
    return out

def select_candidate(candidates, best_f, acq="ei", **kw):
    vals = acquisition_values(candidates, best_f, acq, **kw)
    return max(range(len(vals)), key=lambda i: vals[i])
