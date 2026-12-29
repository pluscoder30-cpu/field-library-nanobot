import nanoprotein as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800])==1 and S.first_gated([561800])==0
def test_resolve(): assert S.resolve_protein(101)==201 and S.resolve_protein(425)==434
def test_resolve_absent():
    try: S.resolve_protein(999); assert False
    except ValueError as e: assert str(e)=="gene absent from the carried tables"
def test_delta(): assert S.conformation_delta([5,10],[3,12])==4 and S.conformation_delta([],[])==0 and S.conformation_delta([7],[7])==0
def test_delta_lengths():
    try: S.conformation_delta([1,2],[1]); assert False
    except ValueError as e: assert str(e)=="conformation lengths must agree"
    try: S.conformation_delta([1],[1,2]); assert False
    except ValueError as e: assert str(e)=="conformation lengths must agree"
def test_misfold(): assert S.misfold_check(561799) is True and S.misfold_check(561800) is False and S.misfold_count([1,561800,561799])==2
def test_binding(): assert S.binding_total([5,10,-3])==12 and S.binding_mean_floor([10,20,25])==18 and S.binding_mean_floor([-5,2])==-2 and S.binding_max([3,9,4])==9
def test_binding_empty():
    try: S.binding_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="binding strengths must not be empty"
def test_subfloor(): assert S.subfloor_count([618033,618034,900000])==1 and S.subfloor_count([])==0
def test_segment_mean(): assert S.segment_mean_floor([618034,618034])==618034
def test_segment_empty():
    try: S.segment_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="conformation segments must not be empty"
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False
def test_order(): S.conformation_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.conformation_delta([9007199254740993],[9007199254740992])==1 and S.binding_total([9007199254740993,1])==9007199254740994 and S.binding_max([9007199254740992,9007199254740993])==9007199254740993 and S.segment_mean_floor([9007199254740993,9007199254740993])==9007199254740993
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
