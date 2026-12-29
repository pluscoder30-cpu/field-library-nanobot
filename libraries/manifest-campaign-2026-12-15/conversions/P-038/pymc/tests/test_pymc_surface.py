
import math, pymcfield as m
DATA = [2.1, 1.9, 2.3, 2.0, 1.8]
def test_posterior_exact():
    mu, sd = m.normal_normal_posterior(DATA, 0.5, 0.0, 10.0)
    pv = 1.0/(1.0/100.0 + 5/0.25); assert abs(mu - pv*(0.0 + sum(DATA)/0.25)) < 1e-12
    assert abs(sd - math.sqrt(pv)) < 1e-12
def test_log_likelihood():
    ll = m.log_likelihood_normal([0.0], 0.0, 1.0)
    assert abs(ll - (-0.5*math.log(2*math.pi))) < 1e-12
def test_draws_reproducible_and_shaped():
    a = m.posterior_draws(2.0, 0.5, 400, seed=7); b = m.posterior_draws(2.0, 0.5, 400, seed=7)
    assert a == b and len(a) == 400
    s = m.draws_summary(a); assert s["n"] == 400 and abs(s["mean"] - 2.0) < 0.35 and 0.2 < s["sd"] < 0.9
def test_summary_exact():
    s = m.draws_summary([1.0, 2.0, 3.0]); assert s["mean"] == 2.0 and abs(s["sd"] - math.sqrt(2.0/3.0)) < 1e-12
