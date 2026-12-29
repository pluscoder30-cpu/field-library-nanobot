import pytest
import nanokinetics as S
def test_rate_at_values(): assert S.rate_at(1,0)==1000 and S.rate_at(2,3)==2411 and S.rate_at(1,9)==2233 and S.rate_at(5,0)==5000
def test_rate_at_refusals():
    with pytest.raises(ValueError, match="step below 1"):
        S.rate_at(0,0)
    with pytest.raises(ValueError, match="step below 1"):
        S.rate_at(-2,3)
    with pytest.raises(ValueError, match="rung outside the ladder"):
        S.rate_at(1,10)
    with pytest.raises(ValueError, match="rung outside the ladder"):
        S.rate_at(1,-1)
def test_count_total_duplicates(): assert S.rate_count([7,7,7])==3 and S.rate_total([7,7,7])==21 and S.curve_total([100,200,300])==600 and S.curve_total([])==0
def test_extrema_ties_empty(): assert S.rate_max([9000,9000,100])==9000 and S.rate_min([100,100])==100 and S.rate_max([])==0 and S.rate_min([])==0
def test_quorum_boundary(): assert S.quorum_passes(5617) is False and S.quorum_passes(5618) is True and S.quorum_passes(5619) is True and S.run_allowed(5617) is False and S.run_allowed(5618) is True
def test_quorum_count(): assert S.quorum_count([5617,5618,5619,2000,5618])==3 and S.quorum_count([])==0
def test_gate_count_first(): assert S.gate_passes(0) is False and S.count_gated([5617,5618])==1 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_seal_roundtrip(): s=S.rate_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_empty_and_dup(): assert S.seal_matches([],S.rate_seal([])) is True and S.rate_seal([5,5])!=S.rate_seal([5])
def test_order(): S.rate_count([1]); assert S.last_call_ordered() is True
