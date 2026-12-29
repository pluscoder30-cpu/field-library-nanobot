import nanoresonance as S
def test_rung_count_and_match(): assert S.rung_count()==10 and S.match_rung(0)==0 and S.match_rung(9)==9 and S.match_rung(5)==5
def test_match_rung_refusals():
    for bad in (-1,10,100):
        try:
            S.match_rung(bad); assert False
        except ValueError: pass
def test_coherence_floor(): assert S.rung_coherence_ok(9717) is True and S.rung_coherence_ok(9716) is False and S.rung_coherence_ok(9999) is True
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.count_gated([5618,5618,100])==2
def test_mode_extrema(): assert S.mode_total([100,200,300])==600 and S.max_mode([300,300,100])==300 and S.min_mode([])==0 and S.max_mode([])==0
def test_resonate_unequal_dup(): assert S.resonate_total([5,9,9],[9,5])==10 and S.resonate_total([],[])==0 and S.resonate_total([3],[9,9])==3
def test_mint_codes(): assert S.carrier_mint(1,0,1)==101 and S.carrier_mint(2,9,9)==299 and S.carrier_mint(1,5,3)==153
def test_mint_refusals():
    for args in ((1,0,0),(1,0,10),(1,10,1),(0,0,1),(1,-1,1),(-1,0,1)):
        try:
            S.carrier_mint(*args); assert False
        except ValueError: pass
def test_order(): S.mode_total([1]); assert S.last_call_ordered() is True
