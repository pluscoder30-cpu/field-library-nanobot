
import math, emceefield as m
def test_log_prob_peak():
    assert m.log_prob_gaussian(0.0) > m.log_prob_gaussian(1.0)
    assert abs(m.log_prob_gaussian(0.0) - 0.0) < 1e-12
def test_chain_length(): assert len(m.run_chain(0.0, 25)) == 25
def test_chain_deterministic():
    assert m.run_chain(0.3, 30, seed=42) == m.run_chain(0.3, 30, seed=42)
def test_chain_seed_changes():
    assert m.run_chain(0.3, 30, seed=1) != m.run_chain(0.3, 30, seed=2)
def test_mean_std():
    c=m.run_chain(0.0, 200); assert abs(m.chain_mean(c)) < 1.0; assert m.chain_std(c) > 0
def test_acceptance_bounds():
    a=m.acceptance_fraction(m.run_chain(0.0, 50)); assert 0.0 <= a <= 1.0
def test_ensemble():
    e=m.ensemble_run(4, 1, 15); assert len(e)==4
def test_acceptance_flat_chain():
    assert m.acceptance_fraction([1.0, 1.0, 1.0]) == 0.0
