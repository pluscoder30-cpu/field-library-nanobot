import nanobiomap as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800,561801])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_layer(): assert S.layer_rank(1)==0 and S.layer_rank(4)==3 and S.layer_count([1,2,2,4],2)==2 and S.first_in_layer([1,2,2,4],2)==1 and S.first_in_layer([1],4)==-1
def test_layer_absent():
    try: S.layer_rank(7); assert False
    except ValueError as e: assert str(e)=="layer absent from the spine layer table"
def test_layer_order(): assert S.layer_order_ok([1,2,3,4]) is True and S.layer_order_ok([1,3,2]) is False and S.layer_order_ok([]) is True
def test_joint_refusal():
    try: S.joint_map_seal([],[1,2]); assert False
    except ValueError as e: assert str(e)=="body map requires its room half"
def test_joint_seal(): s=S.joint_map_seal([1],[2,3]); assert S.joint_map_matches([1],[2,3],s) is True and S.joint_map_matches([1],[2,4],s) is False
def test_neighbours(): assert S.neighbours_count([0,5,0,-3])==2 and S.neighbours_count([])==0
def test_anchor(): assert S.anchor_total([5,10,-3])==12 and S.anchor_mean_floor([10,20,25])==18 and S.anchor_mean_floor([-5,2])==-2 and S.anchor_max([5,10,-3])==10
def test_anchor_empty():
    try: S.anchor_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="anchor values must not be empty"
def test_rung(): assert S.rung_of(0)==0 and S.rung_of(950000)==9 and S.rung_of(250000)==2 and S.rung_of(99999999)==9
def test_rung_negative():
    try: S.rung_of(-1); assert False
    except ValueError as e: assert str(e)=="rung score must not be negative"
def test_freshness(): assert S.freshness_ok(30) is True and S.freshness_ok(31) is False and S.freshness_ok(0) is True
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.anchor_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.anchor_total([9007199254740993,1])==9007199254740994 and S.anchor_max([9007199254740992,9007199254740993])==9007199254740993 and S.anchor_mean_floor([9007199254740993,9007199254740993])==9007199254740993
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
