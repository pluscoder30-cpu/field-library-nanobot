import nanofieldintelligence as S
def test_count_total_duplicates(): assert S.field_count([7,7,7])==3 and S.field_total([7,7,7])==21 and S.field_total([])==0
def test_extrema_ties_empty(): assert S.max_standing([9000,9000,100])==9000 and S.min_standing([100,100])==100 and S.max_standing([])==0 and S.min_standing([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(0) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0
def test_agreement(): assert S.agreement(7000,7000) is True and S.agreement(7000,7001) is False and S.agreement(5618,5618) is True and S.agreement(-1,-1) is True
def test_agreement_count_lengths(): assert S.agreement_count([1,2,3],[1,9,3])==2 and S.agreement_count([1,2],[1,2,3])==2 and S.agreement_count([1,2,3],[1,2])==2 and S.agreement_count([],[])==0 and S.agreement_count([5,5],[5,5])==2
def test_weighted(): assert S.integrate_weighted([1,2,3],2)==12 and S.integrate_weighted([1,2,3],0)==0 and S.integrate_weighted([1,2,3],-1)==-6 and S.integrate_weighted([],5)==0
def test_recall(): assert S.recall_total([10,20,30])==60 and S.recall_total([])==0 and S.recall_total([5,-5])==0
def test_seal_roundtrip(): s=S.intelligence_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9000,0],s) is False and S.seal_matches([],S.intelligence_seal([])) is True and S.intelligence_seal([5,5])!=S.intelligence_seal([5])
def test_order(): S.field_total([1]); assert S.last_call_ordered() is True
