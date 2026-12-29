import nanocalibrationhistory as S
def test_register(): assert S.register_count([1,1,1])==3
def test_manifest(): assert S.manifest_total([8,8,8,8,8,8,8,8])==64
def test_manifest_match(): assert S.manifest_match([1,2,3,4,5,6,7,8],[1,2,3,4,5,6,7,8])==8 and S.manifest_match([1,2],[1,9])==1
def test_lineage_era(): assert S.lineage_total([10,20])==30 and S.era_total([3,4])==7
def test_max_min(): assert S.max_figure([10,99,50])==99 and S.min_figure([10,99,50])==10
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(100) is False
def test_gated(): assert S.count_gated([5618,9000,1])==2 and S.first_gated([1,5618])==1
def test_walk(): assert S.walk_total([2525])==2525
def test_balanced(): assert S.reckon_balanced([8,-8]) is True
def test_determinism_order():
    assert S.manifest_total([1,2])==S.manifest_total([1,2])
    S.register_count([1]); assert S.last_call_ordered() is True
