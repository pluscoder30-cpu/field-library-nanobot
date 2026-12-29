import nanouncertainty as S
def test_count(): assert S.reading_count([1,1,1])==3
def test_totals(): assert S.reading_total([100,200])==300 and S.bound_total([1,10,27])==38
def test_max_min(): assert S.max_bound([1,10,3])==10 and S.min_bound([1,10,3])==1
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False
def test_gated(): assert S.count_gated([7000,100,8000])==2 and S.first_gated([100,7000])==1
def test_closure_spread(): assert S.closure_spread([10,25,15])==15 and S.closure_spread([7])==0
def test_kind_stale(): assert S.kind_count([1,1])==2 and S.stale_count([0,5,0])==2
def test_bounds_refuse_form(): assert S.reading_count([])==0
def test_balanced(): assert S.reckon_balanced([4,-4]) is True
def test_determinism_order():
    assert S.reading_total([1,2])==S.reading_total([1,2])
    S.reading_count([1]); assert S.last_call_ordered() is True
