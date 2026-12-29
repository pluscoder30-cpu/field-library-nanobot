import nanowave as S
def test_tap_count_total_dup(): assert S.tap_count([4,4,4])==3 and S.tap_total([4,4,4])==12 and S.tap_total([])==0
def test_extrema_ties_empty(): assert S.max_tap([9,9,1])==9 and S.min_tap([1,1,9])==1 and S.max_tap([])==0 and S.min_tap([])==0
def test_propagated_floor(): assert S.propagated_total([1000,200],0)==1200 and S.propagated_total([1000,200],5)==1100 and S.propagated_total([150],10)==100 and S.propagated_total([],3)==0
def test_propagated_negative_steps():
    try:
        S.propagated_total([100],-1); assert False
    except ValueError: pass
def test_interfere_unequal(): assert S.interfere_total([1,2,3],[10,20])==33 and S.interfere_total([],[])==0
def test_cir_peak_index_ties(): assert S.cir_peak([100,900,900,200])==900 and S.cir_peak_index([100,900,900,200])==1 and S.cir_peak_index([])==-1 and S.cir_peak([])==0
def test_ambiguity_unequal(): assert S.ambiguity_total([100,900],[900,100,500])==1600 and S.ambiguity_total([5],[5])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.count_gated([5618,100])==1 and S.first_gated([100,5619])==1
def test_order(): S.tap_count([1]); assert S.last_call_ordered() is True
