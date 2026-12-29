import nanoreproducibility as S
def test_count(): assert S.recreate_count([1,1])==2
def test_param(): assert S.param_total([10,20,30])==60 and S.max_param([10,30,20])==30 and S.min_param([10,30,20])==10
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(100) is False
def test_gated(): assert S.count_gated([5618,9000,1])==2 and S.first_gated([1,9000])==1
def test_divergence_first(): assert S.divergence_first([1,2,3],[1,9,3])==1 and S.divergence_first([1,2],[1,2])==-1
def test_divergence_count(): assert S.divergence_count([1,2,3],[9,2,9])==2
def test_identical(): assert S.identical_flag([1,2,3],[1,2,3]) is True and S.identical_flag([1,2],[1,9]) is False
def test_identical_unequal_length_prefix(): assert S.identical_flag([1,2],[1,2,3]) is False
def test_identical_empty_vs_nonempty(): assert S.identical_flag([],[1]) is False and S.identical_flag([1],[]) is False
def test_identical_unequal_length_repeated(): assert S.identical_flag([5,5,5],[5,5]) is False
def test_desk_byte(): assert S.desk_count([1,1,1])==3 and S.byte_total([255,1])==256
def test_fixture_diverge(): assert S.divergence_first([5,5,5,5],[5,5,9,5])==2
def test_determinism_order():
    assert S.param_total([1,2])==S.param_total([1,2])
    S.recreate_count([1]); assert S.last_call_ordered() is True
