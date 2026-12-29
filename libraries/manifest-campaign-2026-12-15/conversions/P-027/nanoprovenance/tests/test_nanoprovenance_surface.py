import nanoprovenance as S
def test_origin(): assert S.origin_count([1,1,1])==3
def test_pin(): assert S.pin_total([100,200,52])==352 and S.max_pin([100,200])==200 and S.min_pin([100,200])==100
def test_custody(): assert S.custody_count([1,1,1,1])==4
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(1) is False
def test_gated(): assert S.count_gated([5618,9000,10])==2 and S.first_gated([10,5618])==1
def test_chain_model(): assert S.chain_total([40,2])==42 and S.model_total([7,8])==15
def test_match(): assert S.match_count([1,2,3],[1,9,3])==2
def test_model_less_refusal_form(): assert S.origin_count([])==0
def test_balanced(): assert S.reckon_balanced([9,-9]) is True
def test_determinism_order():
    assert S.pin_total([1,2])==S.pin_total([1,2])
    S.origin_count([1]); assert S.last_call_ordered() is True
