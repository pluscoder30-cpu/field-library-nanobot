import pytest
import nanostate as S

def test_count_total_dup(): assert S.state_count([7,7,7])==3 and S.state_total([7,7,7])==21 and S.state_total([])==0
def test_extrema(): assert S.state_max([9000,9000,1])==9000 and S.state_min([100,100])==100 and S.state_max([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_open_read(): assert S.state_open([1000,2000])==3000 and S.state_read([1000,2000])==3000 and S.state_open([])==0
def test_advance_forward(): assert S.state_advance(2,5)==5 and S.state_advance(0,1)==1
def test_advance_refused():
    with pytest.raises(ValueError, match="forward only"): S.state_advance(5,5)
    with pytest.raises(ValueError, match="forward only"): S.state_advance(5,3)
def test_freshness_wall(): assert S.state_fresh(30) is True and S.state_fresh(31) is False and S.state_stale(31) is True and S.state_stale(0) is False and S.state_fresh(-1) is True
def test_stamp(): assert S.state_stamp(7)==7 and S.state_stamp(0)==0
def test_seal_and_match():
    s=S.state_close([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False and S.state_seal([5,5])==S.state_close([5,5])
def test_order(): S.state_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.state_total([9007199254740993,1])==9007199254740994 and S.state_total([1152921504606846976,1])==1152921504606846977 and S.state_total([9007199254740993,9007199254740992])==18014398509481985 and S.state_open([9007199254740993,1])==9007199254740994 and S.state_read([9007199254740993,1])==9007199254740994
def test_extrema_distinct_neighbours_past_float_span(): assert S.state_max([9007199254740993,9007199254740992])==9007199254740993 and S.state_min([9007199254740993,9007199254740992])==9007199254740992 and S.state_stamp(9007199254740993)==9007199254740993 and S.state_stamp(4611686018427387904)==4611686018427387904
def test_advance_past_float_span(): assert S.state_advance(9007199254740992,9007199254740993)==9007199254740993
def test_advance_refused_past_float_span():
    with pytest.raises(ValueError, match="forward only"): S.state_advance(9007199254740993,9007199254740992)
def test_seal_past_float_span(): assert S.state_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
