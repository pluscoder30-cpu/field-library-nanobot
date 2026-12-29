import pytest
import nanopareto as S
def test_count_total_dup(): assert S.nanopareto_count([7,7,7])==3 and S.nanopareto_total([7,7,7])==21 and S.nanopareto_total([])==0
def test_extrema(): assert S.nanopareto_max([9000,9000,1])==9000 and S.nanopareto_min([100,100])==100 and S.nanopareto_max([])==0
def test_mean_floor(): assert S.nanopareto_mean([10,3])==6 and S.nanopareto_mean([-5,2])==-2 and S.nanopareto_mean([])==0 and S.nanopareto_mean([5618])==5618
def test_floor_div_negatives_and_large(): assert S.nanopareto_floor_div(-7,2)==-4 and S.nanopareto_floor_div(7,-2)==-4 and S.nanopareto_floor_div(-7,-2)==3 and S.nanopareto_floor_div(4611686018427387904,3)==1537228672809129301 and S.nanopareto_floor_div(9007199254740993,1)==9007199254740993
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_order(): S.nanopareto_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.nanopareto_total([9007199254740993,1])==9007199254740994 and S.nanopareto_total([1152921504606846976,1])==1152921504606846977 and S.nanopareto_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.nanopareto_max([9007199254740993,9007199254740992])==9007199254740993 and S.nanopareto_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.nanopareto_mean([9007199254740993,9007199254740993])==9007199254740993 and S.nanopareto_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.nanopareto_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_pair_diff_past_float_span(): assert S.nanopareto_pair_diff(9007199254740993,9007199254740992)==1 and S.nanopareto_pair_diff(-9007199254740993,1)==-9007199254740994
def test_seal_and_match():
    s=S.nanopareto_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.nanopareto_seal([9007199254740993])==exp and S.seal_matches([9007199254740993],exp) is True and S.seal_matches([9007199254740992],exp) is False
def test_seal_pair_cross_magnitude():
    import hashlib
    exp=hashlib.sha256(repr([[9007199254740993],[4611686018427387904]]).encode()).hexdigest()
    assert S.nanopareto_seal_pair([9007199254740993],[4611686018427387904])==exp and S.seal_pair_matches([9007199254740993],[4611686018427387904],exp) is True and S.seal_pair_matches([4611686018427387904],[9007199254740993],exp) is False

def test_pareto_specific():
    assert S.pareto_dominates([6000,7000],[5618,5618]) is True and S.pareto_dominates([5618,5618],[6000,7000]) is False and S.pareto_dominates([5,5],[5,5]) is False
    assert S.pareto_dominance_margin([10,20],[1,2])==27 and S.pareto_equal_front([1,2],[3,0]) is True and S.pareto_knee_total([100,5618])==5618
    assert S.pareto_trade_total([1000,2000])==3000 and S.pareto_bridge_total([1,2],[3])==6
    assert S.pareto_dominance_margin([9007199254740993],[1])==9007199254740992
def test_pareto_unequal_refused():
    with pytest.raises(ValueError) as e: S.pareto_dominates([1,2],[1])
    assert str(e.value)=="pareto refused: unequal objectives"
    with pytest.raises(ValueError) as e: S.pareto_trade_total([])
    assert str(e.value)=="pareto refused: empty front"

def test_floor_div_by_zero():
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        with pytest.raises(ZeroDivisionError) as e: S.nanopareto_floor_div(a,0)
        assert str(e.value)=="integer division or modulo by zero"
