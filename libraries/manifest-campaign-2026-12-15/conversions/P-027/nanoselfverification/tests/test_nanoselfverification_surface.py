
import nanoselfverification as S
GOOD={"tag_matches":True,"store_gap":0,"call_path_exists":True}
def test_mechanism_control_launch_passes(): assert S.preflight(GOOD)=={"passed": True}
def test_flat_tag_refused():
    r=S.preflight({"tag_matches":False,"store_gap":0,"call_path_exists":True}); assert r["passed"] is False and r["hop"]=="tag"
def test_torn_store_refused_gap_exact():
    r=S.preflight({"tag_matches":True,"store_gap":13056,"call_path_exists":True}); assert r["passed"] is False and r["gap"]==13056
def test_control_pass_digit_for_digit():
    assert S.control_pass([1000,2000,3000],[1000,2000,3000]) is True and S.control_pass([1000,2000],[1000,2001]) is False
def test_receipt_assert_stage_advance():
    assert S.receipt_assert({"stages":[1,2,3,4]}) is True
def test_flat_road_fails_receipt_assert():
    assert S.receipt_assert({"stages":[1,1,1,1]}) is False and S.receipt_assert({"stages":[3,2,4]}) is False
def test_refusal_receipt_names_hop_and_gap():
    r=S.preflight({"tag_matches":True,"store_gap":13056,"call_path_exists":True}); f=S.refusal_receipt(r); assert f["hop"]=="store" and f["gap"]==13056
def test_determinism_and_order():
    assert S.preflight(GOOD)==S.preflight(GOOD)
    S.preflight(GOOD); assert S.last_call_ordered() is True
