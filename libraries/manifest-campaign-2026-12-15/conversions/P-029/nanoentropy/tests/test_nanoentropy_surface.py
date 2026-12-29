import pytest
import nanoentropy as S
def test_count_total_duplicates(): assert S.entropy_count([7,7,7])==3 and S.entropy_total([7,7,7])==21 and S.ledger_total([1,2,3])==6 and S.ledger_total([])==0
def test_extrema_ties_empty(): assert S.entropy_max([9000,9000,100])==9000 and S.entropy_min([100,100])==100 and S.entropy_max([])==0 and S.entropy_min([])==0
def test_spread(): assert S.dispersal_spread([6000,7000,9000])==3000 and S.dispersal_spread([7000,7000])==0 and S.dispersal_spread([])==0
def test_dispersal_total(): assert S.dispersal_total([6000,7000,9000])==4000 and S.dispersal_total([5618])==0 and S.dispersal_total([])==0 and S.dispersal_total([5,5,5])==0
def test_order_gate_boundary(): assert S.order_at(5617) is False and S.order_at(5618) is True and S.order_at(5619) is True and S.gate_passes(0) is False and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_rate(): assert S.dispersal_rate([100,300],2)==100 and S.dispersal_rate([300,100],2)==-100 and S.dispersal_rate([],3)==0 and S.dispersal_rate([7000],5)==0
def test_rate_window_refused():
    with pytest.raises(ValueError, match="window must be positive"):
        S.dispersal_rate([1,2],0)
    with pytest.raises(ValueError, match="window must be positive"):
        S.dispersal_rate([1,2],-3)
def test_seal_roundtrip(): s=S.entropy_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_empty_and_dup(): assert S.seal_matches([],S.entropy_seal([])) is True and S.entropy_seal([5,5])!=S.entropy_seal([5])
def test_order(): S.entropy_count([1]); assert S.last_call_ordered() is True
