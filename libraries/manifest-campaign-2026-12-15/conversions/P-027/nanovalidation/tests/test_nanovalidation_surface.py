import nanovalidation as S
def test_plan(): assert S.plan_count([1,1,1])==3
def test_delta(): assert S.delta_total([100,100],[150,120])==70 and S.before_total([100,100])==200 and S.after_total([150,120])==270
def test_delta_shortfall(): assert S.delta_total([200],[150])==-50
def test_max_min(): assert S.max_reading([5,9,7])==9 and S.min_reading([5,9,7])==5
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False
def test_gated(): assert S.count_gated([5618,10,9000])==2
def test_agreement(): assert S.agreement_count([1,2,3],[1,9,3])==2
def test_census_owed(): assert S.census_owed(10,7)==3
def test_census_balanced(): assert S.census_balanced(10,7,3) is True and S.census_balanced(10,7,2) is False
def test_determinism_order():
    assert S.independent_total([1,2])==S.independent_total([1,2])==3
    S.plan_count([1]); assert S.last_call_ordered() is True
