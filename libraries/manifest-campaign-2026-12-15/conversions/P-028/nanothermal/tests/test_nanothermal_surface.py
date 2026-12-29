import nanothermal as S
def test_count(): assert S.window_count([1,1,1,1])==4 and S.window_count([])==0
def test_total(): assert S.standing_total([1,2,3,4,5])==15 and S.standing_total([])==0 and S.standing_total([5,-5,0])==0
def test_max_min_ties(): assert S.standing_max([4000,9000,6000,9000])==9000 and S.standing_min([4000,9000,6000,4000])==4000
def test_empty_extrema_spread(): assert S.standing_max([])==0 and S.standing_min([])==0 and S.standing_spread([])==0
def test_spread(): assert S.standing_spread([4000,9000,6000])==5000 and S.standing_spread([7000,7000])==0
def test_gate_boundary(): assert S.thermal_gate(5618) is True and S.thermal_gate(5617) is False and S.thermal_gate(5619) is True and S.thermal_gate(0) is False and S.thermal_gate(-100) is False
def test_count_gated_boundary(): assert S.count_in_band([5617,5618,5619,2000,5618])==3 and S.count_in_band([])==0
def test_first_gated(): assert S.first_in_band([4000,5000,7000])==2 and S.first_in_band([1000])==-1 and S.first_in_band([])==-1 and S.first_in_band([5618])==0
def test_couple_gap(): assert S.couple_gap([10,20],[5,5])==20 and S.couple_gap([5],[5])==0 and S.couple_gap([],[1,2])==-3 and S.couple_gap([1,2,3],[10])==-4
def test_drift_balanced(): assert S.drift_balanced([3,-1,-2]) is True and S.drift_balanced([1]) is False and S.drift_balanced([]) is True and S.drift_balanced([0,0]) is True
def test_no_zero_determinism_order():
    assert S.standing_min([4000,9000])>0 and S.standing_total([1,2])==S.standing_total([1,2])
    S.window_count([1]); assert S.last_call_ordered() is True
