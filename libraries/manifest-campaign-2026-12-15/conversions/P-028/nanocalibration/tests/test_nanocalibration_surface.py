import nanocalibration as S
def test_count(): assert S.baseline_count([1,1,1,1])==4 and S.baseline_count([])==0
def test_total(): assert S.drift_total([1,2,3,4,5])==15 and S.drift_total([])==0 and S.drift_total([5,-5,0])==0
def test_max_min_ties(): assert S.drift_max([4000,9000,6000,9000])==9000 and S.drift_min([4000,9000,6000,4000])==4000
def test_empty_extrema_spread(): assert S.drift_max([])==0 and S.drift_min([])==0 and S.drift_spread([])==0
def test_spread(): assert S.drift_spread([4000,9000,6000])==5000 and S.drift_spread([7000,7000])==0
def test_gate_boundary(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False and S.gate_passes(5619) is True and S.gate_passes(0) is False and S.gate_passes(-100) is False
def test_count_gated_boundary(): assert S.count_gated([5617,5618,5619,2000,5618])==3 and S.count_gated([])==0
def test_first_gated(): assert S.first_gated([4000,5000,7000])==2 and S.first_gated([1000])==-1 and S.first_gated([])==-1 and S.first_gated([5618])==0
def test_recal_gap(): assert S.recal_gap([10,20],[5,5])==20 and S.recal_gap([5],[5])==0 and S.recal_gap([],[1,2])==-3 and S.recal_gap([1,2,3],[10])==-4
def test_drift_zero(): assert S.drift_zero([3,-1,-2]) is True and S.drift_zero([1]) is False and S.drift_zero([]) is True and S.drift_zero([0,0]) is True
def test_record_seal(): assert S.record_seal(b'phi-packet')=='7c4e3832ba4708ee4ea8cacbcd12d2b70c62843449dc9d82401c2fd2bf44f91e' and S.record_seal(b'')=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' and S.record_seal(bytearray(b'phi-packet'))=='7c4e3832ba4708ee4ea8cacbcd12d2b70c62843449dc9d82401c2fd2bf44f91e'
def test_no_zero_determinism_order():
    assert S.drift_min([4000,9000])>0 and S.drift_total([1,2])==S.drift_total([1,2])
    S.baseline_count([1]); assert S.last_call_ordered() is True
