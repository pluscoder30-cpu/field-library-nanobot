import nanofield as S
def test_count(): assert S.anchor_count([1,1,1,1])==4 and S.anchor_count([])==0
def test_total(): assert S.field_total([1,2,3,4,5])==15 and S.field_total([])==0 and S.field_total([5,-5,0])==0
def test_max_min_ties(): assert S.field_max([4000,9000,6000,9000])==9000 and S.field_min([4000,9000,6000,4000])==4000
def test_empty_extrema_spread(): assert S.field_max([])==0 and S.field_min([])==0 and S.field_spread([])==0
def test_spread(): assert S.field_spread([4000,9000,6000])==5000 and S.field_spread([7000,7000])==0
def test_gate_boundary(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False and S.gate_passes(5619) is True and S.gate_passes(0) is False and S.gate_passes(-100) is False
def test_count_gated_boundary(): assert S.count_gated([5617,5618,5619,2000,5618])==3 and S.count_gated([])==0
def test_first_gated(): assert S.first_gated([4000,5000,7000])==2 and S.first_gated([1000])==-1 and S.first_gated([])==-1 and S.first_gated([5618])==0
def test_field_delta(): assert S.field_delta([10,20],[5,5])==20 and S.field_delta([5],[5])==0 and S.field_delta([],[1,2])==-3 and S.field_delta([1,2,3],[10])==-4
def test_delta_zero(): assert S.delta_zero([1,2],[3]) is True and S.delta_zero([1],[2]) is False and S.delta_zero([],[]) is True
def test_no_zero_determinism_order():
    assert S.field_min([4000,9000])>0 and S.field_total([1,2])==S.field_total([1,2])
    S.anchor_count([1]); assert S.last_call_ordered() is True
