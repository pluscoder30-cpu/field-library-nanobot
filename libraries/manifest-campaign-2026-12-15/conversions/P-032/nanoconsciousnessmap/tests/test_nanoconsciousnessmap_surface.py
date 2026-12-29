import nanoconsciousnessmap as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_map_total(): assert S.map_total([1,2],[10],[100,200])==313 and S.map_total([5],[5],[5])==15
def test_map_count(): assert S.map_count([1,2],[10],[100,200])==5 and S.map_count([1],[1],[1])==3
def test_map_missing_legs():
    try: S.map_total([],[1],[1]); assert False
    except ValueError as e: assert str(e)=="map refused: knowledge leg missing"
    try: S.map_total([1],[],[1]); assert False
    except ValueError as e: assert str(e)=="map refused: observations leg missing"
    try: S.map_total([1],[1],[]); assert False
    except ValueError as e: assert str(e)=="map refused: objectives leg missing"
    try: S.map_total([],[],[]); assert False
    except ValueError as e: assert str(e)=="map refused: knowledge leg missing"
def test_collective_mean(): assert S.collective_mean_floor([10,20,25])==18 and S.collective_mean_floor([-5,2])==-2
def test_collective_mean_empty():
    try: S.collective_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="map values must not be empty"
def test_map_seal(): s=S.map_seal([1,2],[3],[4]); assert S.map_seal_matches([1,2],[3],[4],s) is True and S.map_seal_matches([1,2],[3],[5],s) is False
def test_map_seal_matches_missing_leg():
    s=S.map_seal([1,2],[3],[4])
    try: S.map_seal_matches([1,2,3],[],[4],s); assert False
    except ValueError as e: assert str(e)=="map refused: observations leg missing"
def test_map_seal_missing_leg():
    try: S.map_seal([],[1],[1]); assert False
    except ValueError as e: assert str(e)=="map refused: knowledge leg missing"
def test_single_seal(): s=S.map_single_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_order(): S.map_total([1],[1],[1]); assert S.last_call_ordered() is True
def test_map_past_float_span(): assert S.map_total([9007199254740993],[1],[9007199254740992])==9007199254740993+1+9007199254740992 and S.map_count([9007199254740993],[9007199254740992],[1])==3
def test_map_seal_past_float_span(): assert S.map_seal([9007199254740993],[1],[2])=="4ebe70caa3b2f3a578edd81e34f0111c27910a793fd0c2ec4847bbe6c6e94fdd" and S.map_seal_matches([9007199254740992],[1],[2],"4ebe70caa3b2f3a578edd81e34f0111c27910a793fd0c2ec4847bbe6c6e94fdd") is False
def test_single_seal_past_float_span(): assert S.map_single_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
