import math
import botorchfield as bo

def test_norm_cdf_pdf():
    assert abs(bo.norm_cdf(0.0) - 0.5) < 1e-12
    assert abs(bo.norm_pdf(0.0) - 0.3989422804014327) < 1e-12

def test_ei_zero_sigma():
    assert bo.expected_improvement(3.0, 0.0, 2.0) == 1.0
    assert bo.expected_improvement(1.0, 0.0, 2.0) == 0.0

def test_ei_positive_above_best():
    assert bo.expected_improvement(2.5, 0.5, 2.0) > 0.5

def test_ei_small_far_below():
    assert bo.expected_improvement(-5.0, 0.1, 2.0) < 1e-6

def test_pi_bounds():
    p = bo.probability_of_improvement(2.5, 0.5, 2.0)
    assert 0.8 < p < 1.0
    assert bo.probability_of_improvement(2.0, 0.0, 2.0) == 0.0

def test_ucb():
    assert abs(bo.upper_confidence_bound(1.0, 0.5, beta=4.0) - 2.0) < 1e-12

def test_select_candidate():
    cands = [(0.0, 0.1), (2.0, 0.5), (1.0, 2.0)]
    assert bo.select_candidate(cands, 1.5, "ei") == 2
    assert bo.select_candidate(cands, 1.5, "ucb", beta=9.0) == 2
    assert bo.select_candidate([(0.0, 0.1), (3.0, 0.5)], 1.5, "ei") == 1

def test_acquisition_values_length():
    vals = bo.acquisition_values([(0.0, 1.0), (1.0, 1.0)], 0.5, "ei")
    assert len(vals) == 2 and vals[1] > vals[0]
