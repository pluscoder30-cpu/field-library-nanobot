import nanoanomaly as S
def test_counts(): assert S.case_count([2,2,1,0])==4 and S.held_count([2,2,1,0])==2 and S.strained_count([2,2,1,0])==1 and S.failed_count([2,2,1,0])==1
def test_departure(): assert S.departure_total([10,20,30])==60 and S.max_departure([10,30,20])==30 and S.min_departure([10,30,20])==10
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(100) is False
def test_gated(): assert S.count_gated([6000,100,9000])==2
def test_watch(): assert S.watch_total([5,5])==10 and S.anomaly_total([3,4])==7
def test_named_not_averaged(): assert S.strained_count([2,1,2])==1
def test_planted_strained(): assert S.case_count([2,1])==2 and S.strained_count([2,1])==1 and S.held_count([2,1])==1
def test_clean_fixture(): assert S.strained_count([2,2])==0 and S.failed_count([2,2])==0
def test_balanced(): assert S.reckon_balanced([6,-6]) is True
def test_determinism_order():
    assert S.departure_total([1,2])==S.departure_total([1,2])
    S.case_count([1]); assert S.last_call_ordered() is True
