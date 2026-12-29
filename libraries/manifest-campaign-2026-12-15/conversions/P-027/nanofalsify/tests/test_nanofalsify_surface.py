import nanofalsify as S
def test_falsifier_count(): assert S.falsifier_count([1]*17)==17
def test_tamper_count(): assert S.tamper_count([1,1,1,1,1])==5
def test_case_total(): assert S.case_total([10,20,30])==60
def test_max_min(): assert S.max_severity([3,9,5])==9 and S.min_severity([3,9,5])==3
def test_gate(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False
def test_gated(): assert S.count_gated([6000,100,9000])==2 and S.first_gated([100,6000])==1
def test_break(): assert S.break_total([4,5])==9
def test_search_register(): assert S.search_total([1,2,3])==6 and S.register_total([2,2])==4
def test_balanced(): assert S.reckon_balanced([5,-5]) is True
def test_determinism_order():
    assert S.case_total([1,2])==S.case_total([1,2])
    S.falsifier_count([1]); assert S.last_call_ordered() is True
