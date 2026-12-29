import pytest
import nanoconsensus as S

def test_count_total_dup(): assert S.consensus_count([7,7,7])==3 and S.consensus_total([7,7,7])==21 and S.consensus_total([])==0
def test_extrema(): assert S.consensus_max([9000,9000,1])==9000 and S.consensus_min([100,100])==100 and S.consensus_max([])==0
def test_mean_floor(): assert S.consensus_mean([10,3])==6 and S.consensus_mean([-5,2])==-2 and S.consensus_mean([])==0 and S.consensus_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_order(): S.consensus_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.consensus_total([9007199254740993,1])==9007199254740994 and S.consensus_total([1152921504606846976,1])==1152921504606846977 and S.consensus_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.consensus_max([9007199254740993,9007199254740992])==9007199254740993 and S.consensus_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.consensus_mean([9007199254740993,9007199254740993])==9007199254740993 and S.consensus_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.consensus_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.consensus_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.consensus_seal([9007199254740993])==exp and S.seal_matches([9007199254740993],exp) is True and S.seal_matches([9007199254740992],exp) is False

def test_consensus_specific():
    assert S.consensus_agreeing([5617,5618,9000])==2 and S.consensus_dissent_total([10000,9000])==1000 and S.consensus_quorum([5618,5618],2)==2
    assert S.consensus_verdict([5618,5618]) is True and S.consensus_verdict([5617,5617]) is False and S.consensus_verdict([]) is False
    assert S.consensus_dissent_total([9007199254740993])==-9007199254730993
def test_consensus_quorum_refused():
    with pytest.raises(ValueError) as e: S.consensus_quorum([5618],2)
    assert str(e.value)=="consensus refused: agreeing 1 needed 2"
