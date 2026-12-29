import pytest
import nanorepair as S

def test_scan(): assert S.repair_scan([1,2,3],[1,9,3])==1 and S.repair_scan([1,2],[1,2])==0 and S.repair_scan([1,2],[1,2,3])==0 and S.defect_count([5,5])==2
def test_heal_delta(): assert S.heal_delta(5000,9500)==4500 and S.heal_delta(9500,5000)==-4500 and S.heal_delta(0,0)==0
def test_target(): assert S.target_passes(9500) is True and S.target_passes(9499) is False and S.target_passes(10000) is True
def test_execute_forward(): assert S.repair_execute(5000,4500)==9500 and S.repair_execute(100,0)==100
def test_execute_refused():
    with pytest.raises(ValueError, match="decohering repair step refused"): S.repair_execute(5000,-1)
def test_verify(): assert S.repair_verify(9500,9500) is True and S.repair_verify(9499,9500) is False
def test_census(): assert S.census_balanced(12,12) is True and S.census_balanced(12,11) is False and S.census_close(12,12)==0
def test_census_close_refused():
    with pytest.raises(ValueError, match="census unbalanced refused: out 12 in 11"): S.census_close(12,11)
def test_plan_seal():
    s=S.repair_plan([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.repair_seal([1])==S.repair_plan([1])
def test_gate_total(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5618,1])==1 and S.repair_total([10,20])==30
def test_order(): S.defect_count([1]); assert S.last_call_ordered() is True
def test_census_close_past_float_span():
    with pytest.raises(ValueError, match="census unbalanced refused: out 9007199254740993 in 9007199254740992"): S.census_close(9007199254740993,9007199254740992)
    assert S.census_balanced(9007199254740993,9007199254740992) is False and S.census_balanced(9007199254740993,9007199254740993) is True and S.census_close(9007199254740993,9007199254740993)==0
def test_scan_delta_past_float_span(): assert S.repair_scan([9007199254740993],[9007199254740992])==1 and S.heal_delta(1,9007199254740993)==9007199254740992 and S.heal_delta(9007199254740993,1)==-9007199254740992 and S.repair_total([9007199254740993,1])==9007199254740994 and S.repair_execute(9007199254740993,1)==9007199254740994 and S.repair_verify(9007199254740993,9007199254740992) is True and S.repair_verify(9007199254740992,9007199254740993) is False
def test_seal_past_float_span():
    s=S.repair_seal([9007199254740993]); assert S.seal_matches([9007199254740993],s) is True and S.seal_matches([9007199254740992],s) is False and S.repair_seal([9007199254740993])!=S.repair_seal([9007199254740992])
