import nanoequilibrium as S
def test_count_total_duplicates(): assert S.standing_count([7,7,7])==3 and S.standing_total([7,7,7])==21 and S.standing_total([])==0
def test_extrema_ties_empty(): assert S.max_coherence([9000,9000,100])==9000 and S.min_coherence([100,100])==100 and S.max_coherence([])==0 and S.min_coherence([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([5619])==0
def test_ground_pair(): assert S.ground_read(1)==3820 and S.ground_read(2)==6180 and S.ground_read(3)==3820 and S.ground_read(100)==6180 and all(S.ground_read(t) in (3820,6180) and S.ground_read(t)!=0 for t in range(1,33))
def test_ground_refusal():
    for bad in (0,-1,-100):
        try:
            S.ground_read(bad); assert False
        except ValueError as e: assert str(e)=="tick must be positive"
def test_hold(): assert S.hold_stands([6000,7000],5618) is True and S.hold_stands([6000,100],5618) is False and S.hold_stands([],5618) is False and S.hold_stands([5618],5618) is True and S.hold_stands([5617],5618) is False
def test_approach(): assert S.approach_gap(4000,9500)==5500 and S.approach_gap(9500,9500)==0 and S.approach_gap(9900,9500)==-400 and S.approach_total([4000,5000],9500)==10000 and S.approach_total([],9500)==0
def test_verdict(): assert S.standing_verdict(5618)=="equilibrium" and S.standing_verdict(5617)=="nonequilibrium" and S.standing_verdict(0)=="nonequilibrium" and S.standing_verdict(9999)=="equilibrium"
def test_seal_roundtrip(): s=S.standing_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([9000,5618],s) is False and S.seal_matches([],S.standing_seal([])) is True
def test_order(): S.standing_total([1]); assert S.last_call_ordered() is True
