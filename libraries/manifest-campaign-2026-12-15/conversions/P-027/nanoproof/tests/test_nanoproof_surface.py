
import nanoproof as S
def test_gate_exact_lands_at_gate(): assert S.threshold_holds(5618) is True
def test_one_below_gate_fails(): assert S.threshold_holds(5617) is False
def test_true_assertion_proves(): assert S.proof_run(S.property_state("all gated",[6000,5618,9000])) is True
def test_false_by_construction_assertion_fails():
    assert S.proof_run(S.property_state("all gated",[6000,4000,9000])) is False
def test_boundary_pair_both_sides():
    a=S.property_state("boundary",[5618]); b=S.property_state("boundary",[5617])
    assert S.proof_run(a) is True and S.proof_run(b) is False
def test_closure_worst_delta_printed(): assert S.closure_measure([1000,1003,999],1000)==3
def test_tamper_counterproof_fails_as_it_must():
    a=S.property_state("all gated",[6000,7000]); assert S.tamper_counterproof(a,1,100) is True
def test_no_true_zero_in_samples(): assert min([5618,6000,9000])>0 and S.proof_run(S.property_state("nz",[5618,6000])) is True
def test_determinism_and_order():
    assert S.closure_measure([1,4],0)==S.closure_measure([1,4],0)
    S.threshold_holds(5618); assert S.last_call_ordered() is True
