import pytest
import nanodefect as S

def test_count_total_dup(): assert S.defect_count([7,7,7])==3 and S.defect_total([7,7,7])==21 and S.defect_total([])==0
def test_extrema(): assert S.defect_max([9000,9000,1])==9000 and S.defect_min([100,100])==100 and S.defect_max([])==0
def test_mean_floor(): assert S.defect_mean([10,3])==6 and S.defect_mean([-5,2])==-2 and S.defect_mean([])==0 and S.defect_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_scan_first(): assert S.defect_scan([1,2,3],[1,9,3])==1 and S.defect_first([1,2,3],[1,9,3])==1 and S.defect_first([5,5],[5,5])==-1 and S.defect_first([5],[5,5])==1 and S.defect_scan([1,2],[1,2,3])==0
def test_delta_class(): assert S.defect_delta([10,5],[3,3])==9 and S.defect_class(0)=="none" and S.defect_class(-4)=="missing" and S.defect_class(7)=="extra"
def test_scan_past_span(): assert S.defect_scan([9007199254740993],[9007199254740992])==1 and S.defect_first([9007199254740993],[9007199254740992])==0 and S.defect_delta([9007199254740993],[9007199254740992])==1 and S.defect_class(9007199254740993)=="extra"
def test_order(): S.defect_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.defect_total([9007199254740993,1])==9007199254740994 and S.defect_total([1152921504606846976,1])==1152921504606846977 and S.defect_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.defect_max([9007199254740993,9007199254740992])==9007199254740993 and S.defect_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.defect_mean([9007199254740993,9007199254740993])==9007199254740993 and S.defect_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.defect_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.defect_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span(): assert S.defect_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
