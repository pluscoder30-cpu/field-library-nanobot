import nanoadapt as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_total_mean(): assert S.adapted_total([5,10,-3])==12 and S.adapted_mean_floor([10,20,25])==18 and S.adapted_mean_floor([-5,2])==-2
def test_mean_empty():
    try: S.adapted_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="adapt values must not be empty"
def test_freshness(): assert S.freshness_passes(30,30) is True and S.freshness_passes(31,30) is False and S.freshness_passes(0,0) is True
def test_freshness_budget_negative():
    try: S.freshness_passes(1,-1); assert False
    except ValueError as e: assert str(e)=="freshness budget must not be negative"
def test_stale_refuse(): assert S.stale_refuse(30,30) is True
def test_stale_refused():
    try: S.stale_refuse(31,30); assert False
    except ValueError as e: assert str(e)=="stale map refused: freshness budget exceeded"
def test_strategy(): assert S.strategy_select(0)==0 and S.strategy_select(1)==1 and S.strategy_select(2)==2 and S.strategy_select(3)==0 and S.strategy_select(7)==1
def test_strategy_negative():
    try: S.strategy_select(-1); assert False
    except ValueError as e: assert str(e)=="condition change must not be negative"
def test_seal(): s=S.adapt_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.adapt_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False
def test_order(): S.adapted_total([1]); assert S.last_call_ordered() is True
def test_strategy_past_float_span(): assert S.strategy_select(9007199254740993)==9007199254740993%3 and S.strategy_select(4611686018427387904)==4611686018427387904%3 and S.freshness_passes(9007199254740992,9007199254740993) is True and S.freshness_passes(9007199254740993,9007199254740992) is False
def test_total_past_float_span(): assert S.adapted_total([9007199254740993,1])==9007199254740993+1
def test_seal_past_float_span(): assert S.adapt_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.adapt_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
