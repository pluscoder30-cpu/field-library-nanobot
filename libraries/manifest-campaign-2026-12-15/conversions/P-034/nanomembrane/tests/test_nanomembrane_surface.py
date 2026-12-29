import nanomembrane as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True
def test_count_first_gated(): assert S.count_gated([561799,561800,561801])==2 and S.first_gated([100])==-1
def test_flux(): assert S.transport_flux(750000,2000000)==1500000 and S.transport_flux(500000,1000000)==500000 and S.transport_flux(0,999999)==0
def test_flux_negative():
    try: S.transport_flux(-1,5); assert False
    except ValueError as e: assert str(e)=="transport coefficient must not be negative"
def test_per_unit(): assert S.flux_per_unit(100,3)==33 and S.flux_per_unit(-5,2)==-3 and S.flux_per_unit(-7,2)==-4
def test_per_unit_bad():
    try: S.flux_per_unit(1,0); assert False
    except ValueError as e: assert str(e)=="units must be positive"
def test_gate_state(): assert S.gate_state(563263)==2 and S.gate_state(563262)==1 and S.gate_state(561800)==1 and S.gate_state(561799)==0 and S.gate_state(950000)==2
def test_permits(): assert S.permits(500000) is True and S.permits(499999) is False
def test_open(): assert S.count_open([563263,563262,900000])==2 and S.first_open([1,563263])==1 and S.first_open([])==-1
def test_integrity(): assert S.integrity_delta(500000,700000)==200000 and S.integrity_delta(700000,500000)==-200000 and S.integrity_ok(5,5) is True and S.integrity_ok(6,5) is False
def test_thickness(): assert S.thickness_total([5,10,-3])==12 and S.thickness_mean_floor([10,20,25])==18 and S.thickness_mean_floor([-5,2])==-2
def test_thickness_empty():
    try: S.thickness_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="membrane layers must not be empty"
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.thickness_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.transport_flux(1000000,9007199254740993)==9007199254740993 and S.thickness_total([9007199254740993,1])==9007199254740994 and S.integrity_delta(9007199254740992,9007199254740993)==1 and S.flux_per_unit(9007199254740993,1)==9007199254740993
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
