import pytest
import nanosensitivity as S
def test_count_total_dup(): assert S.nanosensitivity_count([7,7,7])==3 and S.nanosensitivity_total([7,7,7])==21 and S.nanosensitivity_total([])==0
def test_extrema(): assert S.nanosensitivity_max([9000,9000,1])==9000 and S.nanosensitivity_min([100,100])==100 and S.nanosensitivity_max([])==0
def test_mean_floor(): assert S.nanosensitivity_mean([10,3])==6 and S.nanosensitivity_mean([-5,2])==-2 and S.nanosensitivity_mean([])==0 and S.nanosensitivity_mean([5618])==5618
def test_floor_div_negatives_and_large(): assert S.nanosensitivity_floor_div(-7,2)==-4 and S.nanosensitivity_floor_div(7,-2)==-4 and S.nanosensitivity_floor_div(-7,-2)==3 and S.nanosensitivity_floor_div(4611686018427387904,3)==1537228672809129301 and S.nanosensitivity_floor_div(9007199254740993,1)==9007199254740993
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_order(): S.nanosensitivity_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.nanosensitivity_total([9007199254740993,1])==9007199254740994 and S.nanosensitivity_total([1152921504606846976,1])==1152921504606846977 and S.nanosensitivity_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.nanosensitivity_max([9007199254740993,9007199254740992])==9007199254740993 and S.nanosensitivity_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.nanosensitivity_mean([9007199254740993,9007199254740993])==9007199254740993 and S.nanosensitivity_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.nanosensitivity_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_pair_diff_past_float_span(): assert S.nanosensitivity_pair_diff(9007199254740993,9007199254740992)==1 and S.nanosensitivity_pair_diff(-9007199254740993,1)==-9007199254740994
def test_seal_and_match():
    s=S.nanosensitivity_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.nanosensitivity_seal([9007199254740993])==exp and S.seal_matches([9007199254740993],exp) is True and S.seal_matches([9007199254740992],exp) is False
def test_seal_pair_cross_magnitude():
    import hashlib
    exp=hashlib.sha256(repr([[9007199254740993],[4611686018427387904]]).encode()).hexdigest()
    assert S.nanosensitivity_seal_pair([9007199254740993],[4611686018427387904])==exp and S.seal_pair_matches([9007199254740993],[4611686018427387904],exp) is True and S.seal_pair_matches([4611686018427387904],[9007199254740993],exp) is False

def test_sens_specific():
    assert S.sens_influence_total([-5,3,-2])==10 and S.sens_zero_drivers([0,1,0,2])==2 and S.sens_top([1,9000,3])==9000 and S.sens_floor_value([5,2,9])==2
    assert S.sens_checked_total([1000,2000])==3000 and S.sens_pair_delta([10,5],[3])==12 and S.sens_bridge_total([1,2],[3])==6
    assert S.sens_influence_total([-9007199254740993])==9007199254740993
def test_sens_empty_refused():
    with pytest.raises(ValueError) as e: S.sens_checked_total([])
    assert str(e.value)=="sensitivity refused: empty parameter set"

def test_floor_div_by_zero():
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        with pytest.raises(ZeroDivisionError) as e: S.nanosensitivity_floor_div(a,0)
        assert str(e.value)=="integer division or modulo by zero"
