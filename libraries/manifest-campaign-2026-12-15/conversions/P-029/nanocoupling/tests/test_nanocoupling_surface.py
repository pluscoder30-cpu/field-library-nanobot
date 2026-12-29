import pytest
import nanocoupling as S
def test_count_total_duplicates(): assert S.coupling_count([7,7,7])==3 and S.coupling_total([7,7,7])==21 and S.coupling_total([])==0
def test_extrema_ties_empty(): assert S.coupling_max([9000,9000,100])==9000 and S.coupling_min([100,100])==100 and S.coupling_max([])==0 and S.coupling_min([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(0) is False and S.gate_passes(-100) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,2000,5618])==3 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_couple_degenerate_zero(): assert S.couple_total([10,20],[5,5],0)==30 and S.couple_value(1000,2000,0)==1000
def test_couple_full_and_mid(): assert S.couple_total([10,20],[5,5],10000)==40 and S.couple_value(1000,2000,5000)==2000 and S.couple_value(0,9000,7215)==6493
def test_couple_unequal_lengths(): assert S.couple_total([10,20,30],[5],10000)==15 and S.couple_total([],[5],5000)==0
def test_kappa_of_table_and_floor(): assert S.kappa_of(1)==10000 and S.kappa_of(5)==7922 and S.kappa_of(7)==7215 and S.kappa_of(8)==6180 and S.kappa_of(99)==6180
def test_kappa_refused_outside():
    with pytest.raises(ValueError, match="kappa outside"):
        S.couple_value(1,2,10001)
    with pytest.raises(ValueError, match="kappa outside"):
        S.couple_value(1,2,-1)
def test_decouple_roundtrip_and_refusal():
    c=S.couple_value(1000,2000,5000); assert S.decouple_value(c,1000,5000)==2000
    with pytest.raises(ValueError, match="cannot decouple at kappa 0"):
        S.decouple_value(1000,1000,0)
def test_order(): S.coupling_count([1]); assert S.last_call_ordered() is True
