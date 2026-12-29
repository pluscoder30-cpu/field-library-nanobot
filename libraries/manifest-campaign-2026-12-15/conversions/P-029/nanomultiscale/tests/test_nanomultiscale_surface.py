import nanomultiscale as S
def test_count_total_duplicates(): assert S.scale_count([7,7,7])==3 and S.spine_total([7,7,7])==21 and S.spine_total([])==0
def test_extrema_ties_empty(): assert S.max_coherence([9000,9000,100])==9000 and S.min_coherence([100,100])==100 and S.max_coherence([])==0 and S.min_coherence([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(0) is False and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.count_gated([])==0 and S.first_gated([100,5618])==1 and S.first_gated([])==-1
def test_lift_total(): assert S.lift_total([1,2,3],2)==12 and S.lift_total([1,2,3],0)==0 and S.lift_total([1,2,3],-1)==-6 and S.lift_total([],5)==0
def test_lower_total(): assert S.lower_total([10000,10000],1)==19382 and S.lower_total([],0)==0 and S.lower_total([618],1)==0 and S.lower_total([100],2)==-1136
def test_spine_equal_lengths(): assert S.spine_equal([1,2],[1,2]) is True and S.spine_equal([1,2],[1,2,0]) is False and S.spine_equal([1,2,0],[1,2]) is False and S.spine_equal([],[]) is True and S.spine_equal([1],[2]) is False
def test_refuse_ok(): assert S.scale_refuse(10,10)==10 and S.scale_refuse(10,0)==0
def test_refuse_refusals():
    for cap,size,msg in ((0,1,"cap must be positive"),(-1,1,"cap must be positive"),(10,-1,"size must not be negative"),(10,11,"structure refused at its declared cap")):
        try:
            S.scale_refuse(cap,size); assert False
        except ValueError as e: assert str(e)==msg
def test_seal_roundtrip(): s=S.spine_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False and S.seal_matches([],S.spine_seal([])) is True and S.spine_seal([5,5])!=S.spine_seal([5])
def test_order(): S.spine_total([1]); assert S.last_call_ordered() is True
