import nanowatchdog as S
def test_fresh(): assert S.is_fresh(10,30) is True
def test_stale_refuses_dispatch(): assert S.dispatch_allowed(45,30) is False
def test_fresh_dispatch(): assert S.dispatch_allowed(30,30) is True
def test_missed_surfaced(): assert S.missed_surfaced(5,4) is True and S.missed_count(5,4)==1
def test_no_missed(): assert S.missed_surfaced(4,4) is False and S.missed_count(4,4)==0
def test_heartbeat_absence_failure(): assert S.heartbeat_alive(False) is False and S.heartbeat_alive(True) is True
def test_over_gate(): assert S.watch_over_gate([9000,3000,7000])==2
def test_below_gate(): assert S.watch_below_gate([9000,3000,7000])==1
def test_max_age(): assert S.max_age([5,20,9])==20 and S.max_age([])==0
def test_total_age(): assert S.total_age([5,20,9])==34
def test_any_stale(): assert S.any_stale([5,40],30) is True and S.any_stale([5,20],30) is False
def test_ordered():
    S.is_fresh(1,30); assert S.last_call_ordered() is True
