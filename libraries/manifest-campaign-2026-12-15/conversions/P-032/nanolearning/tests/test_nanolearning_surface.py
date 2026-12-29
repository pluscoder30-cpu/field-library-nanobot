import nanolearning as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.hold_passes(5617) is False and S.hold_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.adopted_count([5618]*7+[100])==7
def test_step(): assert S.learning_step(1000,1000)==1618 and S.learning_step(0,0)==0 and S.learning_step(500,-1000)==-118 and S.learning_step(0,-1)==-1
def test_total_mean(): assert S.coupling_total([5,10,-3])==12 and S.coupling_mean_floor([10,20,25])==18 and S.coupling_mean_floor([-5,2])==-2
def test_mean_empty():
    try: S.coupling_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="coupling values must not be empty"
def test_validated(): assert S.validated_update(1000,1000,1)==1618
def test_unvalidated_refused():
    try: S.validated_update(1000,1000,0); assert False
    except ValueError as e: assert str(e)=="unvalidated outcome refused: no update lands"
    try: S.validated_update(1000,1000,2); assert False
    except ValueError as e: assert str(e)=="validation flag must be 0 or 1"
def test_seal(): s=S.learning_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.learning_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False
def test_order(): S.coupling_total([1]); assert S.last_call_ordered() is True
def test_step_past_float_span(): assert S.learning_step(0,9007199254740993)==(9007199254740993*618)//1000 and S.learning_step(9007199254740993,0)==9007199254740993 and S.validated_update(0,9007199254740993,1)==(9007199254740993*618)//1000
def test_step_large_quotient(): assert S.learning_step(0,4611686018427387904)==(4611686018427387904*618)//1000 and S.learning_step(0,-4611686018427387904)==(-4611686018427387904*618)//1000
def test_total_past_float_span(): assert S.coupling_total([9007199254740993,1])==9007199254740993+1 and S.coupling_total([9007199254740993,9007199254740992])==9007199254740993+9007199254740992
def test_seal_past_float_span(): assert S.learning_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.learning_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
