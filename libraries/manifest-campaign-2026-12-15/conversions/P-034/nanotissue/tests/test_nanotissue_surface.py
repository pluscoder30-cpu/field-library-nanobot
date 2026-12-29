import nanotissue as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800])==1 and S.first_gated([])==-1
def test_family(): assert S.material_family(1)==11 and S.material_family(5)==15
def test_family_absent():
    try: S.material_family(9); assert False
    except ValueError as e: assert str(e)=="tissue class absent from the declared families"
def test_edge(): assert S.longest_edge([100,59431,200])==59431 and S.longest_edge([-5])==-5
def test_edge_empty():
    try: S.longest_edge([]); assert False
    except ValueError as e: assert str(e)=="structure bounds must not be empty"
def test_scale(): assert S.scale_micro(59431)==59431000 and S.scale_micro(466196)==466196000 and S.scale_micro(0)==0
def test_scale_negative():
    try: S.scale_micro(-1); assert False
    except ValueError as e: assert str(e)=="bounds edge must not be negative"
def test_volume(): assert S.volume_total([264,824])==1088 and S.volume_mean_floor([10,20,25])==18 and S.volume_mean_floor([-5,2])==-2
def test_volume_empty():
    try: S.volume_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="volumes must not be empty"
def test_volume_gate(): assert S.within_volume_gate(2131,1000000) is True and S.within_volume_gate(50000,1000000) is True and S.within_volume_gate(50001,1000000) is False and S.within_volume_gate(0,5) is True
def test_volume_gate_bad():
    try: S.within_volume_gate(1,0); assert False
    except ValueError as e: assert str(e)=="base volume must be positive"
    try: S.within_volume_gate(-1,5); assert False
    except ValueError as e: assert str(e)=="volume difference must not be negative"
def test_census(): assert S.node_total([264])==264 and S.element_total([824])==824 and S.coherence_min([700000,618034,900000])==618034
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.volume_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.volume_total([9007199254740993,1])==9007199254740994 and S.scale_micro(9007199254740993)==9007199254740993000 and S.longest_edge([9007199254740992,9007199254740993])==9007199254740993 and S.coherence_min([9007199254740993,9007199254740992])==9007199254740992
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
