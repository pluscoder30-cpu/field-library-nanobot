import nanotelemetry as S
def test_count(): assert S.reading_count([9000,8000,7000])==3
def test_total(): assert S.total_readings([100,200,300])==600
def test_max(): assert S.max_reading([100,500,300])==500 and S.max_reading([])==0
def test_min(): assert S.min_reading([100,500,300])==100 and S.min_reading([])==0
def test_over_gate(): assert S.over_gate([9000,3000,7000])==2
def test_below_gate(): assert S.below_gate([9000,3000,7000])==1
def test_no_true_zero(): assert S.no_true_zero([100,200]) is True and S.no_true_zero([0,200]) is False
def test_kinds_unblended(): assert S.kinds_unblended(["MEASURED","CALCULATED","MEASURED"])==["CALCULATED","MEASURED"]
def test_kind_label(): assert S.kind_label("MEASURED")=="MEASURED" and S.kind_label("CALCULATED")=="CALCULATED"
def test_claim_driver(): assert S.claim_has_driver("sniffer") is True and S.claim_has_driver("") is False
def test_mean_floor(): assert S.mean_floor([10,20,30])==20 and S.mean_floor([])==0
def test_ordered():
    S.reading_count([1]); assert S.last_call_ordered() is True
