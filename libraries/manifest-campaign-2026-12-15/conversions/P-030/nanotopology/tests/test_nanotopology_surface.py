import pytest
import nanotopology as S

def test_count_total(): assert S.topo_count([3,3,3])==3 and S.topo_total([3,3,3])==9 and S.topo_total([])==0 and S.topo_max([])==0
def test_neighbours_path(): assert S.topo_neighbours([1,0,1,1])==3 and S.topo_neighbours([])==0 and S.topo_path([100,200,300])==600
def test_cut_join_roundtrip(): assert S.topo_cut(S.topo_join(700,300),300)==700 and S.topo_join(0,0)==0 and S.topo_cut(500,500)==0
def test_cut_refusals():
    with pytest.raises(ValueError, match="cut exceeds topology"): S.topo_cut(100,101)
    with pytest.raises(ValueError, match="negative"): S.topo_cut(100,-1)
def test_join_checked_gate(): assert S.topo_join_checked(5618)==5618 and S.topo_join_checked(9000)==9000
def test_join_checked_refused():
    with pytest.raises(ValueError, match="below gate"): S.topo_join_checked(5617)
    with pytest.raises(ValueError, match="below gate"): S.topo_join_checked(0)
def test_invariant_view(): assert S.topo_invariant_view([10,20])==30
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5618,1])==1 and S.first_gated([1,5619])==1
def test_form_seal():
    s=S.topo_form([1,2,3]); assert S.seal_matches([1,2,3],s) is True and S.seal_matches([1,2],s) is False and S.topo_seal([4])==S.topo_form([4])
def test_order(): S.topo_count([1]); assert S.last_call_ordered() is True
def test_exact_join_cut_past_float_span(): assert S.topo_join(9007199254740993,1)==9007199254740994 and S.topo_cut(9007199254740993,9007199254740992)==1 and S.topo_cut(S.topo_join(9007199254740993,1),1)==9007199254740993 and S.topo_join_checked(9007199254740993)==9007199254740993 and S.topo_total([9007199254740993,1])==9007199254740994 and S.topo_neighbours([9007199254740993,1])==9007199254740994 and S.topo_path([1152921504606846976,1])==1152921504606846977 and S.topo_max([9007199254740993,9007199254740992])==9007199254740993
def test_cut_refusals_past_float_span():
    with pytest.raises(ValueError, match="cut exceeds topology"): S.topo_cut(100,9007199254740993)
    with pytest.raises(ValueError, match="negative"): S.topo_cut(9007199254740993,-1)
def test_seal_past_float_span(): assert S.topo_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.topo_form([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
