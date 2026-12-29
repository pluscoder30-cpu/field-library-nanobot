import nanogeometry as S
def test_count(): assert S.lattice_count([1,1,1,1])==4 and S.lattice_count([])==0
def test_total(): assert S.slot_total([1,2,3,4,5])==15 and S.slot_total([])==0 and S.slot_total([5,-5,0])==0
def test_max_min_ties(): assert S.slot_max([4000,9000,6000,9000])==9000 and S.slot_min([4000,9000,6000,4000])==4000
def test_empty_extrema_spread(): assert S.slot_max([])==0 and S.slot_min([])==0 and S.slot_spread([])==0
def test_spread(): assert S.slot_spread([4000,9000,6000])==5000 and S.slot_spread([7000,7000])==0
def test_gate_boundary(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False and S.gate_passes(5619) is True and S.gate_passes(0) is False and S.gate_passes(-100) is False
def test_count_gated_boundary(): assert S.count_gated([5617,5618,5619,2000,5618])==3 and S.count_gated([])==0
def test_first_gated(): assert S.first_gated([4000,5000,7000])==2 and S.first_gated([1000])==-1 and S.first_gated([])==-1 and S.first_gated([5618])==0
def test_relate_gap(): assert S.relate_gap([10,20],[5,5])==20 and S.relate_gap([5],[5])==0 and S.relate_gap([],[1,2])==-3 and S.relate_gap([1,2,3],[10])==-4
def test_relate_first(): assert S.relate_first([1,2,3],[1,9,3])==1 and S.relate_first([1,2],[1,2])==-1 and S.relate_first([1,2],[1,2,3])==2 and S.relate_first([],[])==-1 and S.relate_first([],[1])==0
def test_volume_balanced(): assert S.volume_balanced([3,-1,-2]) is True and S.volume_balanced([1]) is False and S.volume_balanced([]) is True and S.volume_balanced([0,0]) is True
def test_no_zero_determinism_order():
    assert S.slot_min([4000,9000])>0 and S.slot_total([1,2])==S.slot_total([1,2])
    S.lattice_count([1]); assert S.last_call_ordered() is True
