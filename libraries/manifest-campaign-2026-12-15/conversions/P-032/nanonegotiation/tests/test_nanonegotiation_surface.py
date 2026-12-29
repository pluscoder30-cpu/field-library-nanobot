import pytest
import nanonegotiation as S

def test_count_total_dup(): assert S.negotiation_count([7,7,7])==3 and S.negotiation_total([7,7,7])==21 and S.negotiation_total([])==0
def test_extrema(): assert S.negotiation_max([9000,9000,1])==9000 and S.negotiation_min([100,100])==100 and S.negotiation_max([])==0
def test_mean_floor(): assert S.negotiation_mean([10,3])==6 and S.negotiation_mean([-5,2])==-2 and S.negotiation_mean([])==0 and S.negotiation_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_order(): S.negotiation_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.negotiation_total([9007199254740993,1])==9007199254740994 and S.negotiation_total([1152921504606846976,1])==1152921504606846977 and S.negotiation_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.negotiation_max([9007199254740993,9007199254740992])==9007199254740993 and S.negotiation_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.negotiation_mean([9007199254740993,9007199254740993])==9007199254740993 and S.negotiation_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.negotiation_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.negotiation_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.negotiation_seal([9007199254740993])==exp and S.seal_matches([9007199254740993],exp) is True and S.seal_matches([9007199254740992],exp) is False

def test_negotiation_specific():
    assert S.negotiation_owed(10,4)==6 and S.negotiation_bid_total([1,2])==3 and S.negotiation_deadlock_check(3,3)==3 and S.negotiation_counter([1],[2,3])==6
    assert S.negotiation_owed(9007199254740993,9007199254740992)==1 and S.negotiation_settle_check(9007199254740993,1,9007199254740992)==9007199254740993
def test_negotiation_refusals():
    with pytest.raises(ValueError) as e: S.negotiation_settle_check(10,4,5)
    assert str(e.value)=="negotiation refused: granted 10 served 4 owed 5"
    with pytest.raises(ValueError) as e: S.negotiation_deadlock_check(4,3)
    assert str(e.value)=="negotiation refused: rounds 4 bound 3"
