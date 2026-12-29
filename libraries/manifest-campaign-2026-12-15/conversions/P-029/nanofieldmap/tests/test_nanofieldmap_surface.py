import nanofieldmap as S
def test_count_total_duplicates(): assert S.map_count([7,7,7])==3 and S.map_total([7,7,7])==21 and S.map_total([])==0
def test_extrema_ties_empty(): assert S.max_reading([9000,9000,100])==9000 and S.min_reading([100,100])==100 and S.max_reading([])==0 and S.min_reading([])==0
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.gate_passes(-1) is False
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100,200])==-1 and S.first_gated([5618])==0 and S.first_gated([])==-1
def test_tick_advance(): assert S.tick_advance(5,1)==6 and S.tick_advance(5,0)==5 and S.tick_advance(0,1)==1
def test_tick_advance_refusal():
    for bad in (2,-1,100):
        try:
            S.tick_advance(5,bad); assert False
        except ValueError as e: assert str(e)=="unknown refresh outcome"
def test_tick_error_cap(): assert S.tick_error_count([])==0 and S.tick_error_count([1,2,3])==3 and S.tick_error_count([1]*8)==8 and S.tick_error_count([1]*20)==8
def test_half_map(): assert S.half_map_stands(1,1) is True and S.half_map_stands(0,5) is False and S.half_map_stands(5,0) is False and S.half_map_stands(0,0) is False and S.half_map_stands(-1,5) is False
def test_stale_boundary(): assert S.map_stale(30,30) is False and S.map_stale(31,30) is True and S.map_stale(0,30) is False and S.map_stale(-5,30) is False
def test_seal_roundtrip(): s=S.map_seal([5618,9000]); assert S.seal_matches([5618,9000],s) is True and S.seal_matches([5618],s) is False and S.seal_matches([],S.map_seal([])) is True and S.map_seal([5,5])!=S.map_seal([5])
def test_order(): S.map_total([1]); assert S.last_call_ordered() is True
