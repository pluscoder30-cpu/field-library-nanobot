import pytest
import nanomorph as S

def test_count_total_dup(): assert S.morph_count([7,7,7])==3 and S.morph_total([7,7,7])==21 and S.morph_total([])==0
def test_extrema(): assert S.morph_max([9000,9000,1])==9000 and S.morph_min([100,100])==100 and S.morph_max([])==0
def test_mean_floor(): assert S.morph_mean([10,3])==6 and S.morph_mean([-5,2])==-2 and S.morph_mean([])==0 and S.morph_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_order(): S.morph_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.morph_total([9007199254740993,1])==9007199254740994 and S.morph_total([1152921504606846976,1])==1152921504606846977 and S.morph_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.morph_max([9007199254740993,9007199254740992])==9007199254740993 and S.morph_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.morph_mean([9007199254740993,9007199254740993])==9007199254740993 and S.morph_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.morph_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.morph_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.morph_seal([9007199254740993])==exp and S.seal_matches([9007199254740993],exp) is True and S.seal_matches([9007199254740992],exp) is False

def test_morph_specific():
    assert S.morph_formation_total([3,4])==7 and S.morph_slot_check(8,8)==8 and S.morph_collapse_check(243)==243 and S.morph_free_slots(10,3)==7
    assert S.morph_squad_total([9007199254740993],[1])==9007199254740994 and S.morph_free_slots(9007199254740993,9007199254740992)==1
def test_morph_refusals():
    with pytest.raises(ValueError) as e: S.morph_slot_check(9,8)
    assert str(e.value)=="morph refused: occupied 9 capacity 8"
    with pytest.raises(ValueError) as e: S.morph_collapse_check(244)
    assert str(e.value)=="morph refused: population 244 bound 243"
