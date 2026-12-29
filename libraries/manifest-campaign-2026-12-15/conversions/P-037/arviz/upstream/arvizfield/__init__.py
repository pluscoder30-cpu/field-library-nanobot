"""ArviZ core documented surface — upstream-semantics side (plain form).

Bayesian inference diagnostics and summary statistics at the documented
surface: pooled mean / sd, split-R-hat, effective sample size, HDI and
MCSE over posterior draws (chains x draws). Plain values throughout.
"""
import math

def _flat(chains):
    return [float(x) for ch in chains for x in ch]

def _mean(xs): return math.fsum(xs) / len(xs)

def _var(xs):
    m = _mean(xs); return math.fsum((x - m) ** 2 for x in xs) / (len(xs) - 1)

def mean(chains): return _mean(_flat(chains))

def sd(chains): return math.sqrt(_var(_flat(chains)))

def ess(chains):
    xs = _flat(chains); n = len(xs); m = _mean(xs); var = _var(xs)
    if var == 0.0: return float(n)
    total = 0.0
    for t in range(1, min(n, 201)):
        num = math.fsum((xs[i] - m) * (xs[i + t] - m) for i in range(n - t))
        rho = num / (var * (n - 1))
        if rho < 0.01: break
        total += rho
    return n / (1.0 + 2.0 * total)

def rhat(chains):
    split = []
    for ch in chains:
        h = len(ch) // 2
        split.append([float(x) for x in ch[:h]]); split.append([float(x) for x in ch[h:2 * h]])
    n = len(split[0])
    means = [_mean(s) for s in split]
    w = _mean([_var(s) for s in split])
    b = n * _var(means)
    var_plus = ((n - 1.0) / n) * w + b / n
    return math.sqrt(var_plus / w)

def hdi(chains, prob=0.94):
    xs = sorted(_flat(chains)); n = len(xs)
    k = max(1, int(math.ceil(prob * n)))
    best = min(range(n - k + 1), key=lambda i: xs[i + k - 1] - xs[i])
    return (xs[best], xs[best + k - 1])

def mcse(chains): return sd(chains) / math.sqrt(ess(chains))

def summary(chains):
    return {"mean": mean(chains), "sd": sd(chains), "ess": ess(chains),
            "rhat": rhat(chains), "hdi_lo": hdi(chains)[0], "hdi_hi": hdi(chains)[1],
            "mcse": mcse(chains)}
