import nanotrust as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_total(): assert S.trust_total([5,10,-3])==12 and S.trust_total([])==0
def test_mean_floor(): assert S.trust_mean_floor([10,20,25])==18 and S.trust_mean_floor([-5,2])==-2 and S.trust_mean_floor([-7])==-7
def test_mean_empty():
    try: S.trust_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="trust values must not be empty"
def test_above_blank(): assert S.reading_above_blank(6000,100) is True and S.reading_above_blank(100,100) is False and S.reading_above_blank(50,100) is False
def test_two_sided_gate(): assert S.two_sided_gate(6000,50,100) is True and S.two_sided_gate(50,50,100) is False and S.two_sided_gate(6000,6000,100) is False and S.two_sided_gate(6000,100,100) is True
def test_stale(): assert S.stale_flag(31,30) is True and S.stale_flag(30,30) is False and S.stale_flag(0,30) is False
def test_stale_budget_negative():
    try: S.stale_flag(1,-1); assert False
    except ValueError as e: assert str(e)=="freshness budget must not be negative"
def test_decayed(): assert S.decayed_trust(1000,31,30)==500 and S.decayed_trust(1000,30,30)==1000 and S.decayed_trust(-5,31,30)==-3
def test_seal(): s=S.trust_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.trust_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.trust_total([1]); assert S.last_call_ordered() is True
def test_total_past_float_span(): assert S.trust_total([9007199254740993,1])==9007199254740993+1 and S.trust_total([9007199254740993,9007199254740992])==9007199254740993+9007199254740992 and S.trust_total([9007199254740993,-9007199254740993])==0
def test_neighbours_past_float_span(): assert S.reading_above_blank(9007199254740993,9007199254740992) is True and S.reading_above_blank(9007199254740992,9007199254740993) is False and S.two_sided_gate(9007199254740993,0,9007199254740992) is True
def test_seal_past_float_span(): assert S.trust_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.trust_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
