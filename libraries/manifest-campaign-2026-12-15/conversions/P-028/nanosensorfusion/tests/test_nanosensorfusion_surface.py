import nanosensorfusion as S
def test_count(): assert S.provenance_count([1,1,1,1])==4 and S.provenance_count([])==0
def test_total(): assert S.fuse_total([1,2,3,4,5])==15 and S.fuse_total([])==0 and S.fuse_total([5,-5,0])==0
def test_max_min_ties(): assert S.fuse_max([4000,9000,6000,9000])==9000 and S.fuse_min([4000,9000,6000,4000])==4000
def test_empty_extrema_spread(): assert S.fuse_max([])==0 and S.fuse_min([])==0 and S.fuse_spread([])==0
def test_spread(): assert S.fuse_spread([4000,9000,6000])==5000 and S.fuse_spread([7000,7000])==0
def test_gate_boundary(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False and S.gate_passes(5619) is True and S.gate_passes(0) is False and S.gate_passes(-100) is False
def test_count_gated_boundary(): assert S.count_gated([5617,5618,5619,2000,5618])==3 and S.count_gated([])==0
def test_first_gated(): assert S.first_gated([4000,5000,7000])==2 and S.first_gated([1000])==-1 and S.first_gated([])==-1 and S.first_gated([5618])==0
def test_joint_total(): assert S.joint_total([1,2],[3,4])==10 and S.joint_total([],[])==0 and S.joint_total([5],[])==5
def test_conflict_count(): assert S.conflict_count([1,2,3],[1,9,3])==1 and S.conflict_count([1,2],[1,2,3])==0 and S.conflict_count([],[])==0 and S.conflict_count([7,7],[7,8])==1
def test_match_count(): assert S.match_count([1,2,3],[1,9,3])==2 and S.match_count([1,2],[1,2,3])==2 and S.match_count([5,5],[5,5])==2
def test_conflict_first(): assert S.conflict_first([1,2,3],[1,9,3])==1 and S.conflict_first([1,2],[1,2])==-1 and S.conflict_first([1,2],[1,2,3])==2 and S.conflict_first([],[])==-1 and S.conflict_first([],[1])==0
def test_no_zero_determinism_order():
    assert S.fuse_min([4000,9000])>0 and S.fuse_total([1,2])==S.fuse_total([1,2])
    S.provenance_count([1]); assert S.last_call_ordered() is True
