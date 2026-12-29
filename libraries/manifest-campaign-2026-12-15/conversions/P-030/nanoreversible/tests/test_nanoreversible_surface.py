import pytest
import nanoreversible as S

def test_snapshot_seal():
    s=S.snapshot([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618],s) is False and S.snapshot_seal([3])==S.snapshot([3])
def test_reverse_roundtrip(): assert S.reverse([10,20,30])==60 and S.restore([10,20],[10,20]) is True and S.restore_diff([10,20],[10,20])==0
def test_restore_diff_lengths(): assert S.restore_diff([1,2,3],[1,2])==3 and S.restore([1,2],[1,2,3]) is False and S.restore_diff([-5],[5])==10 and S.restore([],[]) is True
def test_reversal_cost(): assert S.reversal_cost(10000)==0 and S.reversal_cost(5618)==4382 and S.reversal_cost(9000)==1000
def test_reversal_refused_below_gate():
    with pytest.raises(ValueError, match="reversal would spend below gate"): S.reversal_cost(5617)
    with pytest.raises(ValueError, match="reversal would spend below gate"): S.reversal_cost(0)
def test_invariant_all_rungs(): assert all(S.invariant_millihz(r)==40134946 for r in range(10))
def test_invariant_refused():
    with pytest.raises(ValueError, match="rung outside ladder"): S.invariant_millihz(10)
    with pytest.raises(ValueError, match="rung outside ladder"): S.invariant_millihz(-1)
def test_ground(): assert S.ground_reading()==6180
def test_counts_gate(): assert S.snapshot_count([7,7,7])==3 and S.snapshot_total([7,7])==14 and S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.count_gated([5618,5619,1])==2
def test_duplicates(): assert S.restore([7,7],[7,7]) is True and S.restore_diff([7,7],[7,8])==1
def test_order(): S.snapshot_count([1]); assert S.last_call_ordered() is True
def test_restore_past_float_span(): assert S.restore([9007199254740993],[9007199254740992]) is False and S.restore_diff([9007199254740993],[9007199254740992])==1 and S.restore([9007199254740993],[9007199254740993]) is True and S.restore_diff([1],[1,9007199254740993])==9007199254740993 and S.restore_diff([1],[1,-9007199254740993])==9007199254740993
def test_totals_past_float_span(): assert S.snapshot_total([9007199254740993,1])==9007199254740994 and S.reverse([9007199254740993,1])==9007199254740994 and S.reversal_cost(9007199254740993)==-9007199254730993 and S.snapshot_total([1152921504606846976,-1])==1152921504606846975
def test_invariant_span_exact(): assert S.snapshot_total([40134946*9007199254740993])==361503455700269998041378 and S.reverse([40134946*9007199254740993])==361503455700269998041378
def test_seal_past_float_span():
    s=S.snapshot_seal([9007199254740993]); assert S.seal_matches([9007199254740993],s) is True and S.seal_matches([9007199254740992],s) is False and S.snapshot_seal([9007199254740993])!=S.snapshot_seal([9007199254740992])
