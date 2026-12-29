import pytest
import nanoconservation as S
def test_count_total_duplicates(): assert S.account_count([7,7,7])==3 and S.account_total([7,7,7])==21 and S.account_total([])==0 and S.account_max([9000,9000,100])==9000 and S.account_max([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(0) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_census_owed(): assert S.census_owed(10,7)==3 and S.census_owed(7,10)==-3 and S.census_owed(5,5)==0
def test_census_balanced(): assert S.census_balanced(5,5) is True and S.census_balanced(5,6) is False
def test_exchange_net_unequal_lengths(): assert S.exchange_net([1,2],[3])==0 and S.exchange_net([10,20],[5,5])==20 and S.exchange_net([],[1,2])==-3 and S.exchange_net([1,2,3],[10])==-4
def test_exchange_balanced(): assert S.exchange_balanced([1,2],[3]) is True and S.exchange_balanced([1],[2]) is False and S.exchange_balanced([],[]) is True
def test_close_check_balanced(): assert S.close_check(8,8)==0
def test_close_check_refuses_unbalanced():
    with pytest.raises(ValueError, match="unbalanced census refused"):
        S.close_check(8,7)
    with pytest.raises(ValueError, match="unbalanced census refused"):
        S.close_check(0,1)
def test_seal_roundtrip(): s=S.balance_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False and S.seal_matches([],S.balance_seal([])) is True and S.balance_seal([5,5])!=S.balance_seal([5])
def test_order(): S.account_count([1]); assert S.last_call_ordered() is True
