import nanotensorfield as S
def test_count_total_duplicates(): assert S.tensor_count([7,7,7])==3 and S.tensor_total([7,7,7])==21
def test_extrema_ties_empty(): assert S.max_standing([9000,9000,100])==9000 and S.min_standing([100,100])==100 and S.max_standing([])==0 and S.min_standing([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0
def test_contract_direction(): assert S.contract_total([1,2,3],2)==12 and S.contract_total([1,2,3],0)==0 and S.contract_total([1,2,3],-1)==-6 and S.contract_total([],5)==0
def test_flow_total(): assert S.flow_total([10,20,30])==60 and S.flow_total([])==0
def test_seal_roundtrip(): s=S.tensor_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_empty_and_dup(): assert S.seal_matches([],S.tensor_seal([])) is True and S.tensor_seal([5,5])!=S.tensor_seal([5])
def test_order(): S.tensor_count([1]); assert S.last_call_ordered() is True
