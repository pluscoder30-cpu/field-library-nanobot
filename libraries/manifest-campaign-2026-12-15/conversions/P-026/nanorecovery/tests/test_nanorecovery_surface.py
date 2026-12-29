import nanorecovery as S
def test_restore_as_found(): assert S.restore_value(4242)==4242
def test_census_balanced(): assert S.census_balanced(10,6,4) is True and S.census_balanced(10,6,3) is False
def test_recall_balanced(): assert S.recall_balanced(12,12) is True and S.recall_balanced(12,11) is False
def test_why_sealed():
    n=S.why_count(); assert S.seal_why("coherence-not-held") is True; assert S.why_count()==n+1
def test_repair_reverified(): assert S.repair_verified(0) is True and S.repair_verified(1) is False
def test_missed_entered(): assert S.missed_entered(1)==1 and S.missed_entered(0)==0
def test_report_names(): assert S.report_names_failure("morning: NightRun failed","NightRun") is True and S.report_names_failure("morning: all well","NightRun") is False
def test_total_recalled(): assert S.total_recalled([3,4,5])==12
def test_max_snapshot(): assert S.max_snapshot([10,50,30])==50 and S.max_snapshot([])==0
def test_stop_floor_not_zero(): assert S.stop_floor()==618 and S.stop_floor()!=0
def test_ordered():
    S.restore_value(1); assert S.last_call_ordered() is True
