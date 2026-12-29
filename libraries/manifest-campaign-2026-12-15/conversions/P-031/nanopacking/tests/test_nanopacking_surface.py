import pytest
import nanopacking as S

def test_count_total_dup(): assert S.packing_count([7,7,7])==3 and S.packing_total([7,7,7])==21 and S.packing_total([])==0
def test_extrema(): assert S.packing_max([9000,9000,1])==9000 and S.packing_min([100,100])==100 and S.packing_max([])==0
def test_mean_floor(): assert S.packing_mean([10,3])==6 and S.packing_mean([-5,2])==-2 and S.packing_mean([])==0 and S.packing_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_propose_score_fit(): assert S.packing_propose([1000,2000])==3000 and S.packing_score(8,8)==10000 and S.packing_score(1,3)==3333 and S.packing_score(-1,3)==-3334 and S.packing_fit(5,9)==4 and S.packing_fit(9,9)==0
def test_score_refused():
    with pytest.raises(ValueError, match="no slots"): S.packing_score(1,0)
def test_fit_refused_exact_past_span():
    with pytest.raises(ValueError) as e: S.packing_fit(9007199254740993,9007199254740992)
    assert str(e.value)=="packing fit refused: need 9007199254740993 volume 9007199254740992"
def test_score_past_span(): assert S.packing_score(9007199254740993,9007199254740993)==10000 and S.packing_fit(1,9007199254740993)==9007199254740992
def test_order(): S.packing_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.packing_total([9007199254740993,1])==9007199254740994 and S.packing_total([1152921504606846976,1])==1152921504606846977 and S.packing_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.packing_max([9007199254740993,9007199254740992])==9007199254740993 and S.packing_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.packing_mean([9007199254740993,9007199254740993])==9007199254740993 and S.packing_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.packing_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.packing_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span(): assert S.packing_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
