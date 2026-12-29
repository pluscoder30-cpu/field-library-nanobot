import pytest
import nanoblueprint as S

def test_count_total(): assert S.plan_count([1,2,3])==3 and S.plan_total([10,20])==30 and S.plan_total([])==0 and S.plan_max([5,9,9])==9
def test_check_resolvable(): assert S.blueprint_check([1,2,3],[1,2,3,4])==0 and S.blueprint_ready([1,2],[1,2]) is True
def test_check_gaps(): assert S.blueprint_check([1,9,2,9],[1,2])==2 and S.blueprint_gap_count([9],[1])==1 and S.blueprint_ready([9],[1]) is False and S.blueprint_check([],[1])==0 and S.blueprint_check([1],[])==1
def test_draft_checked_ok(): assert S.blueprint_draft_checked([1,2],[1,2,3])==S.blueprint_seal([1,2])
def test_draft_checked_refused():
    with pytest.raises(ValueError, match="unresolvable part refused: 9"): S.blueprint_draft_checked([1,9,8],[1,2])
def test_draft_seal():
    s=S.blueprint_draft([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618],s) is False
def test_gate(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5618,1,5619])==2 and S.first_gated([1,5618])==1
def test_duplicates(): assert S.blueprint_check([9,9],[1])==2 and S.plan_count([7,7])==2
def test_negative_parts(): assert S.blueprint_check([-1,1],[-1,1])==0 and S.blueprint_check([-1],[1])==1
def test_empty_plan(): assert S.blueprint_draft([])==S.blueprint_seal([]) and S.blueprint_ready([],[]) is True
def test_order(): S.plan_count([1]); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.plan_total([9007199254740993,1])==9007199254740994 and S.plan_max([9007199254740993,9007199254740992])==9007199254740993 and S.plan_total([1152921504606846976,-1])==1152921504606846975 and S.plan_total([-9007199254740993,-1])==-9007199254740994
def test_check_distinct_past_float_span(): assert S.blueprint_check([9007199254740993],[9007199254740992])==1 and S.blueprint_check([9007199254740993],[9007199254740993])==0 and S.blueprint_gap_count([9007199254740993],[9007199254740992])==1 and S.blueprint_ready([9007199254740993],[9007199254740992]) is False
def test_draft_checked_message_past_float_span():
    with pytest.raises(ValueError, match="unresolvable part refused: 9007199254740993"): S.blueprint_draft_checked([9007199254740993],[1])
def test_seal_past_float_span():
    s=S.blueprint_seal([9007199254740993]); assert S.seal_matches([9007199254740993],s) is True and S.seal_matches([9007199254740992],s) is False and S.blueprint_seal([9007199254740993])!=S.blueprint_seal([9007199254740992])
