import nanokernel as S
def test_seat_count(): assert S.seat_count([1,1,1,1,1])==5
def test_total_coherence(): assert S.total_coherence([7000,8000,9000])==24000
def test_max_min(): assert S.max_coherence([4000,9000,6000])==9000 and S.min_coherence([4000,9000,6000])==4000
def test_gate_both_ways(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False and S.gate_passes(9000) is True
def test_count_gated(): assert S.count_gated([4000,5618,9000,2000])==2
def test_first_gated(): assert S.first_gated([4000,5000,7000])==2 and S.first_gated([1000,2000])==-1
def test_heartbeat_reckoning(): assert S.reckon_balanced([3,-1,-2]) is True and S.reckon_balanced([1,1]) is False and S.heartbeat_total([3,-1,-2])==0
def test_loop_advance(): assert S.advance_loop(100,25)==125 and S.loop_total([100,200,300])==600
def test_no_true_zero(): assert S.min_coherence([4000,9000,5618])>0 and S.total_coherence([1,2,3])>0
def test_determinism_and_order():
    assert S.total_coherence([7000,8000])==S.total_coherence([7000,8000])
    S.seat_count([1]); assert S.last_call_ordered() is True
