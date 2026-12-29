
import nanorealitycheck as S
MEAS={"channel":"instrument","claimed":"measurement"}
TEST={"channel":"dataset","claimed":"measurement"}
GREEN={"blank":0,"marker_blank":0,"spike":7}
def test_side_labels_in_their_own_terms():
    assert S.side_label(MEAS)=="physical measurement" and S.side_label({"channel":"dataset"})=="incoming/test side"
def test_mislabelled_test_side_refused_at_intake():
    r=S.intake_check(TEST); assert r["accepted"] is False
def test_measured_record_accepted(): assert S.intake_check(MEAS)["accepted"] is True
def test_channel_separate_leaves_live_paths_untouched():
    r=S.channel_separate(["live-a","live-b"],"dataset-test"); assert r["live"]==["live-a","live-b"] and r["beside"]=="dataset-test"
def test_controls_green(): assert S.control_run(**GREEN)["green"] is True
def test_blank_firing_refuses(): assert S.control_run(3,0,7)["green"] is False
def test_spike_silent_refuses(): assert S.control_run(0,0,0)["green"] is False
def test_comparison_without_controls_does_not_stand():
    assert S.comparison_stands(MEAS,None) is False and S.comparison_stands(MEAS,GREEN) is True
def test_boundary_stated(): assert "not a particle identification" in S.boundary_state()
def test_paired_reading_both_printed_neither_relabelled():
    assert S.paired_reading(0,211)=={"static":0,"motion":211}
def test_determinism_and_order():
    assert S.control_run(**GREEN)==S.control_run(**GREEN)
    S.side_label(MEAS); assert S.last_call_ordered() is True
