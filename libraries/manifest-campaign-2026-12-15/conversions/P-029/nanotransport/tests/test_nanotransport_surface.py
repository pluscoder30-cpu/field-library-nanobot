import pytest
import nanotransport as S
def test_fidelity_zero_distance(): assert S.fidelity(0,1)==1.0 and S.fidelity(0,7)==1.0 and S.fidelity_milli(0,2)==10000
def test_fidelity_decreases(): assert 0<S.fidelity(10,1)<S.fidelity(1,1)<1 and S.fidelity_milli(10,1)<S.fidelity_milli(1,1)
def test_transport_coherence_full_and_decay(): assert S.transport_coherence(10000,0,1)==10000 and S.transport_coherence(9000,10,1)<9000 and S.transport_coherence(0,5,1)==0
def test_arrival_gate_boundary(): assert S.arrival_stands(5617) is False and S.arrival_stands(5618) is True and S.arrival_stands(5619) is True and S.gate_passes(0) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_count_total_duplicates(): assert S.transport_count([7,7,7])==3 and S.transport_total([7,7,7])==21 and S.transport_total([])==0
def test_diffuse(): assert S.diffuse_total([10,20],3)==36 and S.diffuse_total([],5)==0 and S.diffuse_total([5],0)==5
def test_diffuse_negative_steps_refused():
    with pytest.raises(ValueError, match="steps must be non-negative"):
        S.diffuse_total([1],-1)
def test_fidelity_refusals():
    with pytest.raises(ValueError, match="lambda must be positive"):
        S.fidelity(1,0)
    with pytest.raises(ValueError, match="lambda must be positive"):
        S.fidelity(1,-2)
    with pytest.raises(ValueError, match="distance must be non-negative"):
        S.fidelity(-1,1)
def test_fidelity_tiny_lambda_accepted(): assert S.fidelity(0,0.00005)==1.0 and S.fidelity(1,0.00005)==0.0 and S.fidelity(0,0.00009)==1.0 and S.fidelity_milli(0,0.00005)==10000 and S.fidelity_milli(1,0.00005)==0 and S.fidelity_milli(0,0.00009)==10000
def test_fidelity_tiny_lambda_boundary_and_values(): assert S.fidelity(0,0.0001)==1.0 and S.fidelity_milli(0,0.0001)==10000 and S.fidelity_milli(0.00005,0.00005)==5390 and S.fidelity_milli(0.00009,0.00009)==5390 and S.fidelity_milli(0.0001,0.0001)==5390 and S.fidelity_milli(0.00005,0.0001)==7341
def test_fidelity_tiny_lambda_refusals():
    with pytest.raises(ValueError, match="lambda must be positive"):
        S.fidelity(0,0)
    with pytest.raises(ValueError, match="lambda must be positive"):
        S.fidelity(1,-0.00005)
    with pytest.raises(ValueError, match="lambda must be positive"):
        S.fidelity_milli(0,0)
    with pytest.raises(ValueError, match="lambda must be positive"):
        S.fidelity_milli(0,-2)
def test_plan(): assert S.plan_count([1,1,1,1])==4 and S.plan_count([])==0 and S.plan_total([100,200,300])==600
def test_order(): S.transport_count([1]); assert S.last_call_ordered() is True
