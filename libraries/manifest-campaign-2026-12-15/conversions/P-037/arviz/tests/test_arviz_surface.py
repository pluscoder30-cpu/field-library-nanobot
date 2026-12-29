import math
import arvizfield as az

CHAINS = [[0.1, 0.4, -0.2, 0.9, 0.3, -0.5, 0.7, 0.2, 0.0, 0.6],
          [0.2, -0.1, 0.5, 0.8, -0.3, 0.1, 0.4, 0.9, -0.4, 0.3]]

def test_mean_and_sd():
    assert abs(az.mean(CHAINS) - 0.245) < 1e-9
    assert az.sd(CHAINS) > 0.4

def test_summary_keys():
    s = az.summary(CHAINS)
    assert set(s) == {"mean", "sd", "ess", "rhat", "hdi_lo", "hdi_hi", "mcse"}
    assert s["hdi_lo"] <= s["mean"] <= s["hdi_hi"]

def test_rhat_near_one_for_similar_chains():
    assert az.rhat(CHAINS) < 1.1

def test_rhat_large_for_shifted_chains():
    shifted = [[x + 5.0 for x in CHAINS[0]], CHAINS[1]]
    assert az.rhat(shifted) > 1.5

def test_ess_bounds():
    e = az.ess(CHAINS)
    assert 0 < e <= 20.0

def test_hdi_width_and_order():
    lo, hi = az.hdi(CHAINS, 0.9)
    assert lo < hi and hi - lo <= 1.4

def test_mcse_positive_and_below_sd():
    assert 0 < az.mcse(CHAINS) < az.sd(CHAINS)

def test_constant_chain():
    c = [[1.0] * 10, [1.0] * 10]
    assert az.mean(c) == 1.0 and az.sd(c) == 0.0 and az.ess(c) == 20.0
