import nanofaulttolerance as S
def test_torn_refused(): assert S.torn_detected(5,4) is True and S.open_allowed(5,4) is False
def test_intact_open(): assert S.open_allowed(5,5) is True
def test_corrupt_seats_zero(): assert S.seat_payloads([9000,3000,8000])==0
def test_good_seats(): assert S.seat_payloads([9000,8000])==2
def test_unbalanced_refuses_close(): assert S.close_census(10,6,3) is False
def test_balanced_closes(): assert S.close_census(10,6,4) is True and S.census_balanced(10,6,4) is True
def test_failure_both_halves():
    n=S.failure_count(); assert S.record_failure("gate","reverify") is True; assert S.failure_count()==n+1 and "gate" in S.failure_names()
def test_repair(): assert S.repair_verified(0) is True and S.repair_verified(2) is False
def test_total(): assert S.total_coherence([1000,2000,500])==3500
def test_min(): assert S.min_coherence([9000,6000])==6000 and S.min_coherence([])==0
def test_ordered():
    S.census_balanced(1,1,0); assert S.last_call_ordered() is True
