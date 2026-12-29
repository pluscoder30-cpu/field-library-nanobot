import pytest
import nanostability as S

def test_count_total_dup(): assert S.stability_count([7,7,7])==3 and S.stability_total([7,7,7])==21 and S.stability_total([])==0
def test_extrema(): assert S.stability_max([9000,9000,1])==9000 and S.stability_min([100,100])==100 and S.stability_max([])==0
def test_mean_floor(): assert S.stability_mean([10,3])==6 and S.stability_mean([-5,2])==-2 and S.stability_mean([])==0 and S.stability_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_read_margin_watch(): assert S.stability_read([9000,5618,7000])==5618 and S.stability_read([])==0 and S.stability_margin(5618)==0 and S.stability_margin(9000)==3382 and S.stability_margin(0)==-5618 and S.stability_watch([5617,5618,5619,0])==2
def test_stop(): assert S.stability_stop(5618)==5618 and S.stability_stop(9007199254740993)==9007199254740993
def test_stop_refused_exact():
    with pytest.raises(ValueError) as e: S.stability_stop(5617)
    assert str(e.value)=="stability stop: coherence 5617 below gate 5618"
def test_margin_past_span(): assert S.stability_margin(9007199254740993)==9007199254735375 and S.stability_read([9007199254740993,9007199254740992])==9007199254740992
def test_order(): S.stability_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.stability_total([9007199254740993,1])==9007199254740994 and S.stability_total([1152921504606846976,1])==1152921504606846977 and S.stability_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.stability_max([9007199254740993,9007199254740992])==9007199254740993 and S.stability_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.stability_mean([9007199254740993,9007199254740993])==9007199254740993 and S.stability_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.stability_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.stability_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span(): assert S.stability_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
