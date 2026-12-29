
import nanodrift as S
def test_recheck_prints_delta(): assert S.standing_recheck(5000,5012)==12 and S.standing_recheck(5000,5000)==0
def test_drift_grades(): assert S.drift_grade(0,20)=="none" and S.drift_grade(12,20)=="within" and S.drift_grade(45,20)=="past"
def test_torn_store_refused_at_exact_gap():
    r=S.digest_watch(26112,13056); assert r["gap"]==13056 and r["refused"] is True
def test_whole_store_opens(): r=S.digest_watch(13056,13056); assert r["gap"]==0 and r["refused"] is False
def test_planted_slow_change_grades_at_planted_size():
    d=S.standing_recheck(8000,8045); assert d==45 and S.drift_grade(d,20)=="past"
def test_correction_by_addendum_original_stands():
    c=S.dated_correction("standing text 2026-12-01","addendum 2026-12-10: figure moved by 45"); assert c[0]=="standing text 2026-12-01" and len(c)==2
def test_determinism_and_order():
    assert S.drift_grade(12,20)==S.drift_grade(12,20)
    S.drift_grade(12,20); assert S.last_call_ordered() is True
