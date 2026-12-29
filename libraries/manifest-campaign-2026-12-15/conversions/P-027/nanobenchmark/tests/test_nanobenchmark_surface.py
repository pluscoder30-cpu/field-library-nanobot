import nanobenchmark as S
def test_count(): assert S.benchmark_count([1,1,1,1])==4
def test_paired(): assert S.static_total([100,200])==300 and S.field_total([100,200])==300 and S.paired_gap([150,200],[100,200])==50
def test_differing(): assert S.differing_count([1,2,3],[1,9,3])==1 and S.differing_count([1,2],[1,2])==0
def test_register(): assert S.register_total([1741,0])==1741
def test_max_min(): assert S.max_score([10,99,50])==99 and S.min_score([10,99,50])==10
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(0+5617) is False
def test_gated(): assert S.count_gated([5618,9000,10])==2
def test_absent(): assert S.absent_count([0,5,0,7])==2
def test_balanced(): assert S.reckon_balanced([3,-3]) is True
def test_determinism_order():
    assert S.field_total([1,2])==S.field_total([1,2])
    S.benchmark_count([1]); assert S.last_call_ordered() is True
