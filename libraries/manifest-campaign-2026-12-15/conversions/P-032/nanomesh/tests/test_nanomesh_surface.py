import pytest
import nanomesh as S

def test_count_total_dup(): assert S.mesh_count([7,7,7])==3 and S.mesh_total([7,7,7])==21 and S.mesh_total([])==0
def test_extrema(): assert S.mesh_max([9000,9000,1])==9000 and S.mesh_min([100,100])==100 and S.mesh_max([])==0
def test_mean_floor(): assert S.mesh_mean([10,3])==6 and S.mesh_mean([-5,2])==-2 and S.mesh_mean([])==0 and S.mesh_mean([5618])==5618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-5) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619,5618])==3 and S.first_gated([1,2])==-1 and S.first_gated([])==-1
def test_order(): S.mesh_count([1]); assert S.last_call_ordered() is True
def test_exact_total_past_float_span(): assert S.mesh_total([9007199254740993,1])==9007199254740994 and S.mesh_total([1152921504606846976,1])==1152921504606846977 and S.mesh_total([9007199254740993,9007199254740992])==18014398509481985
def test_extrema_distinct_neighbours_past_float_span(): assert S.mesh_max([9007199254740993,9007199254740992])==9007199254740993 and S.mesh_min([9007199254740993,9007199254740992])==9007199254740992
def test_mean_past_float_span(): assert S.mesh_mean([9007199254740993,9007199254740993])==9007199254740993 and S.mesh_mean([4611686018427387904,4611686018427387904])==4611686018427387904 and S.mesh_mean([-9007199254740993,-9007199254740993])==-9007199254740993
def test_seal_and_match():
    s=S.mesh_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618,9001],s) is False
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.mesh_seal([9007199254740993])==exp and S.seal_matches([9007199254740993],exp) is True and S.seal_matches([9007199254740992],exp) is False

def test_mesh_specific():
    assert S.mesh_single_hop([5617,5618,5619])==2 and S.mesh_relay_reach([4617,4618,5618])==2 and S.mesh_unreached([1,5618,2])==2
    assert S.mesh_dispatch([1000,2000])==3000 and S.mesh_bridge_total([1,2],[3])==6
    assert S.mesh_dispatch([9007199254740993,1])==9007199254740994
def test_mesh_dropped_refused():
    with pytest.raises(ValueError) as e: S.mesh_dispatch([])
    assert str(e.value)=="mesh refused: dropped transport"
