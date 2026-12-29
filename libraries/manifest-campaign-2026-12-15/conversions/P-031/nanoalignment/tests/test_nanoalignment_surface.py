import pytest
import nanoalignment as S

def test_count_total_dup(): assert S.alignment_count([7,7,7])==3 and S.alignment_total([7,7,7])==21 and S.alignment_total([])==0
def test_extrema(): assert S.alignment_max([9000,9000,1])==9000 and S.alignment_min([100,100])==100 and S.alignment_max([])==0
def test_mean_floor(): assert S.alignment_mean([10,3])==6 and S.alignment_mean([-5,2])==-2 and S.alignment_mean([])==0 and S.alignment_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_read_error_correct(): assert S.alignment_read([1000,2000])==3000 and S.alignment_error(100,97)==-3 and S.alignment_correct(-3)==3 and S.alignment_correct(9007199254740993)==-9007199254740993
def test_within_check(): assert S.alignment_within(-5,5) is True and S.alignment_within(6,5) is False and S.alignment_within(0,0) is True and S.alignment_check(-5,5)==-5
def test_check_refused_exact_past_span():
    with pytest.raises(ValueError) as e: S.alignment_check(9007199254740993,9007199254740992)
    assert str(e.value)=="alignment refused: error 9007199254740993 bound 9007199254740992"
def test_error_past_span(): assert S.alignment_error(9007199254740992,9007199254740993)==1 and S.alignment_within(9007199254740993,9007199254740993) is True
def test_order(): S.alignment_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.alignment_total([9007199254740993,1])==9007199254740994 and S.alignment_total([1152921504606846976,1])==1152921504606846977 and S.alignment_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.alignment_max([9007199254740993,9007199254740992])==9007199254740993 and S.alignment_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.alignment_mean([9007199254740993,9007199254740993])==9007199254740993 and S.alignment_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.alignment_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.alignment_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span(): assert S.alignment_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
