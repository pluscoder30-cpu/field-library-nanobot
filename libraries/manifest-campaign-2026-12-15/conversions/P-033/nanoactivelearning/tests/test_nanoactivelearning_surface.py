import nanoactivelearning as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_total(): assert S.learning_total([5,10,-3])==12 and S.learning_total([])==0
def test_mean_floor(): assert S.learning_mean_floor([10,20,25])==18 and S.learning_mean_floor([-5,2])==-2 and S.learning_mean_floor([-7])==-7
def test_mean_empty():
    try: S.learning_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="learning values must not be empty"
def test_seal(): s=S.learning_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.learning_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.learning_total([1]); assert S.last_call_ordered() is True
def test_total_past_float_span(): assert S.learning_total([9007199254740993,1])==9007199254740993+1 and S.learning_total([9007199254740993,9007199254740992])==9007199254740993+9007199254740992 and S.learning_total([9007199254740993,-9007199254740993])==0
def test_seal_past_float_span(): assert S.learning_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.learning_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_gap(): assert S.gap_score(30,100)==70 and S.gap_score(100,100)==0 and S.gap_score(150,100)==0
def test_select(): assert S.select_experiment([10,70,40])==1 and S.select_experiment([70,70,10])==0 and S.select_experiment([5])==0
def test_select_empty():
    try: S.select_experiment([]); assert False
    except ValueError as e: assert str(e)=="gaps must not be empty"
def test_teach_gain(): assert S.teach_gain(40,75)==35 and S.teach_gain(75,40)==-35
def test_intake(): assert S.intake_matches([1,2],[1,2]) is True and S.intake_matches([1,2],[1,3]) is False and S.intake_matches([1,2],[1]) is False and S.intake_matches([1],[1,2]) is False and S.intake_matches([],[]) is True
def test_neighbours_past_float_span(): assert S.gap_score(9007199254740992,9007199254740993)==1 and S.gap_score(9007199254740993,9007199254740992)==0 and S.select_experiment([9007199254740992,9007199254740993])==1 and S.teach_gain(9007199254740992,9007199254740993)==1

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
