import nanobiomarker as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800])==1 and S.first_gated([100])==-1
def test_register(): assert S.register_lookup(1001)==11 and S.register_lookup(2001)==21 and S.register_resolves(1002) is True and S.register_resolves(9999) is False
def test_register_absent():
    try: S.register_lookup(9999); assert False
    except ValueError as e: assert str(e)=="code absent from the register"
def test_coupling(): assert S.coupling_value(0)==528 and S.coupling_value(3)==2236 and S.coupling_value(6)==9545
def test_coupling_absent():
    try: S.coupling_value(4); assert False
    except ValueError as e: assert str(e)=="rung absent from the declared couplings"
def test_agree(): assert S.agree(5,5) is True and S.agree(5,6) is False and S.agreement_count([1,2,3],[1,9,3])==2 and S.disagreement_count([1,2,3],[1,9,3])==1 and S.agreement_count([],[])==0
def test_agree_lengths():
    try: S.agreement_count([1,2],[1]); assert False
    except ValueError as e: assert str(e)=="finding lengths must agree"
    try: S.disagreement_count([1],[1,2]); assert False
    except ValueError as e: assert str(e)=="finding lengths must agree"
def test_delta(): assert S.indicator_delta(249885,950000)==700115 and S.indicator_delta(950000,249885)==-700115
def test_reads(): assert S.read_total([5,10,-3])==12 and S.read_mean_floor([10,20,25])==18 and S.read_mean_floor([-5,2])==-2 and S.read_max([3,9,4])==9
def test_reads_empty():
    try: S.read_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="indicator values must not be empty"
def test_floor_crossings(): assert S.floor_crossings([618033,618034,100,950000])==2 and S.floor_crossings([])==0
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.read_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.read_total([9007199254740993,1])==9007199254740994 and S.indicator_delta(9007199254740992,9007199254740993)==1 and S.read_max([9007199254740992,9007199254740993])==9007199254740993 and S.agreement_count([9007199254740993],[9007199254740993])==1 and S.disagreement_count([9007199254740993],[9007199254740992])==1
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
