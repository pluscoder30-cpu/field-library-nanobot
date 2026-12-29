import nanoreputation as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_total(): assert S.reputation_total([5,10,-3])==12 and S.reputation_total([])==0
def test_mean_floor(): assert S.reputation_mean_floor([10,20,25])==18 and S.reputation_mean_floor([-5,2])==-2
def test_mean_empty():
    try: S.reputation_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="reputation values must not be empty"
def test_best_worst(): assert S.best_score([3,9,4])==9 and S.worst_score([3,9,4])==3 and S.best_score([-5])==-5 and S.worst_score([7,7])==7
def test_best_empty():
    try: S.best_score([]); assert False
    except ValueError as e: assert str(e)=="reputation values must not be empty"
    try: S.worst_score([]); assert False
    except ValueError as e: assert str(e)=="reputation values must not be empty"
def test_adopted(): assert S.adopted_count([5617,5618,5619,0])==2 and S.adopted_count([])==0
def test_lanes_separate(): assert S.physical_lane_total([1,2])==3 and S.field_lane_total([10,20])==30 and S.physical_lane_total([])==0 and S.field_lane_total([])==0
def test_seal(): s=S.reputation_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.reputation_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([3],[1,2],s) is False
def test_order(): S.reputation_total([1]); assert S.last_call_ordered() is True
def test_extrema_past_float_span(): assert S.best_score([9007199254740992,9007199254740993])==9007199254740993 and S.worst_score([9007199254740993,9007199254740992])==9007199254740992 and S.best_score([9007199254740993,9007199254740993])==9007199254740993
def test_total_past_float_span(): assert S.reputation_total([9007199254740993,1])==9007199254740993+1 and S.physical_lane_total([9007199254740993])==9007199254740993 and S.field_lane_total([9007199254740992])==9007199254740992
def test_seal_past_float_span(): assert S.reputation_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.reputation_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
