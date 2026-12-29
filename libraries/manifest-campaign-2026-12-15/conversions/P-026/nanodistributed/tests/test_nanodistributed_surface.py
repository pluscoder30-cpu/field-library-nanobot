import nanodistributed as S
def test_commission_count(): assert S.commission_count([1,1,1])==3 and S.lane_count([1,1])==2
def test_yield_totals(): assert S.total_yield([40,60,25])==125 and S.max_yield([40,60,25])==60 and S.min_yield([40,60,25])==25
def test_returns(): assert S.count_returned([2,1,2],2)==2 and S.first_returned([1,2,2],2)==1
def test_per_commission(): assert S.yield_per_commission(1000,10)==100 and S.yield_per_commission(1000,0)==0 and S.total_yield_per([1000,900],[10,9])==200
def test_ancestry_whole(): assert S.ancestry_whole([5,7,9],[5,7,9]) is True and S.ancestry_whole([5,7,9],[5,7,8]) is False
def test_scope(): assert S.count_over_scope([10,90,20],50)==1 and S.has_yield(125,100) is True
def test_ordered():
    S.commission_count([1]); assert S.last_call_ordered() is True
