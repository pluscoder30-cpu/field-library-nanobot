import pytest
import nanoassemblygraph as S

def test_count_total_dup(): assert S.graph_count([7,7,7])==3 and S.graph_total([7,7,7])==21 and S.graph_total([])==0
def test_extrema(): assert S.graph_max([9000,9000,1])==9000 and S.graph_min([100,100])==100 and S.graph_max([])==0
def test_mean_floor(): assert S.graph_mean([10,3])==6 and S.graph_mean([-5,2])==-2 and S.graph_mean([])==0 and S.graph_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_graph_form_ready(): assert S.graph_form([1000,2000])==3000 and S.graph_ready([5618,9000]) is True and S.graph_ready([5618,5617]) is False and S.graph_ready([]) is False
def test_cycle(): assert S.graph_cycle_check(3,2) is False and S.graph_cycle_check(3,3) is True and S.graph_cycle_check(3,5) is True
def test_cycle_refused():
    with pytest.raises(ValueError, match="no nodes"): S.graph_cycle_check(0,0)
def test_close(): assert S.graph_close(4,4)==4
def test_close_refused_exact():
    with pytest.raises(ValueError) as e: S.graph_close(9007199254740992,9007199254740993)
    assert str(e.value)=="graph close refused: accounted 9007199254740992 of 9007199254740993"
def test_close_past_span(): assert S.graph_close(9007199254740993,9007199254740993)==9007199254740993 and S.graph_cycle_check(9007199254740993,9007199254740992) is False
def test_order(): S.graph_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.graph_total([9007199254740993,1])==9007199254740994 and S.graph_total([1152921504606846976,1])==1152921504606846977 and S.graph_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.graph_max([9007199254740993,9007199254740992])==9007199254740993 and S.graph_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.graph_mean([9007199254740993,9007199254740993])==9007199254740993 and S.graph_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.graph_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.graph_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span(): assert S.graph_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
