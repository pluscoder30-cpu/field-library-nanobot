import pytest
import nanodynamics as S
def test_evolve_zero_and_steps(): assert S.evolve_value(1000,0)==1000 and S.evolve_value(1000,1)==1382 and S.evolve_value(1000,3)==2146 and S.evolve_value(0,2)==764
def test_evolve_total(): assert S.evolve_total([1000,2000],2)==4528 and S.evolve_total([],5)==0 and S.evolve_total([5618],0)==5618
def test_evolve_negative_ticks_refused():
    with pytest.raises(ValueError, match="ticks must be non-negative"):
        S.evolve_value(100,-1)
    with pytest.raises(ValueError, match="ticks must be non-negative"):
        S.evolve_total([100],-2)
def test_landing_generative_step(): assert S.landing_value(1000)==1382 and S.landing_value(S.landing_value(1000))==1764 and S.landing_value(0)==382
def test_tick_count_total(): assert S.tick_count([1,1,1])==3 and S.tick_count([])==0 and S.tick_total([100,200,300])==600 and S.state_max([9000,9000,100])==9000 and S.state_max([])==0
def test_freshness_boundary(): assert S.is_fresh(0) is True and S.is_fresh(30) is True and S.is_fresh(31) is False and S.is_fresh(300) is False
def test_dispatch_check(): assert S.dispatch_check(30) is True and S.dispatch_check(0) is True
def test_dispatch_stale_refused():
    with pytest.raises(ValueError, match="map stale past budget"):
        S.dispatch_check(31)
def test_stop_ground(): assert S.stop_value(9000)==6180 and S.stop_value(0)==6180 and S.stop_value(6180)>0
def test_gate_count_first(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_order(): S.tick_count([1]); assert S.last_call_ordered() is True
