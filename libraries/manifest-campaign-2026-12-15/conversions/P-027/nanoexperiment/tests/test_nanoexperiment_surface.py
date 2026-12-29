import nanoexperiment as S
def test_declare_count(): assert S.declare_count([1,1,1,1])==4
def test_carrier_total(): assert S.carrier_total([1,2,3,4,5])==15
def test_max_min(): assert S.max_bar([4000,9000,6000])==9000 and S.min_bar([4000,9000,6000])==4000
def test_gate_both_ways(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False
def test_count_gated(): assert S.count_gated([4000,5618,9000,2000])==2
def test_first_gated(): assert S.first_gated([4000,5000,7000])==2 and S.first_gated([1000])==-1
def test_artefact_and_run(): assert S.artefact_total([10,20,30])==60 and S.run_total([7000,8000])==15000 and S.stage_count([1,1,1])==3
def test_paired_gap(): assert S.paired_gap([10,20],[5,5])==20 and S.paired_gap([5],[5])==0
def test_balanced(): assert S.reckon_balanced([3,-1,-2]) is True and S.reckon_balanced([1]) is False
def test_no_zero_determinism_order():
    assert S.min_bar([4000,9000])>0 and S.carrier_total([1,2])==S.carrier_total([1,2])
    S.declare_count([1]); assert S.last_call_ordered() is True
