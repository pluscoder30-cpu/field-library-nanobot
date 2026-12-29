import nanopredict as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_total(): assert S.predict_total([5,10,-3])==12 and S.predict_total([])==0
def test_mean_floor(): assert S.predict_mean_floor([10,20,25])==18 and S.predict_mean_floor([-5,2])==-2 and S.predict_mean_floor([-7])==-7
def test_mean_empty():
    try: S.predict_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="predict values must not be empty"
def test_floor_div(): assert S.predict_floor_div(7,2)==3 and S.predict_floor_div(-7,2)==-4 and S.predict_floor_div(7,-2)==-4 and S.predict_floor_div(-7,-2)==3 and S.predict_floor_div(0,5)==0
def test_floor_div_by_zero():
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try: S.predict_floor_div(a,0); assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
def test_seal(): s=S.predict_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.predict_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.predict_total([1]); assert S.last_call_ordered() is True
def test_total_past_float_span(): assert S.predict_total([9007199254740993,1])==9007199254740993+1 and S.predict_total([9007199254740993,9007199254740992])==9007199254740993+9007199254740992 and S.predict_total([9007199254740993,-9007199254740993])==0
def test_seal_past_float_span(): assert S.predict_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.predict_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
def test_range(): assert S.predict_range([5,10,-3])==13 and S.predict_range([7])==0
def test_range_empty():
    try: S.predict_range([]); assert False
    except ValueError as e: assert str(e)=="predict values must not be empty"
def test_band_count(): assert S.predict_band_count([0,50,100,150],0,100)==3 and S.predict_band_count([],0,100)==0 and S.predict_band_count([5617,5618,5619],5618,5618)==1
def test_band_passes(): assert S.predict_band_passes(100,0,100) is True and S.predict_band_passes(101,0,100) is False and S.predict_band_passes(-1,0,100) is False
def test_band_inverted():
    try: S.predict_band_count([1],100,0); assert False
    except ValueError as e: assert str(e)=="band interval must not be inverted"
    try: S.predict_band_passes(1,100,0); assert False
    except ValueError as e: assert str(e)=="band interval must not be inverted"
def test_update(): assert S.update_total([5,10],7)==22 and S.update_total([],-3)==-3
def test_neighbours_past_float_span(): assert S.predict_band_passes(9007199254740993,9007199254740992,9007199254740993) is True and S.predict_band_passes(9007199254740992,9007199254740993,9007199254740994) is False and S.update_total([9007199254740993],1)==9007199254740994 and S.predict_band_count([9007199254740992,9007199254740993],9007199254740993,9007199254740993)==1 and S.predict_floor_div(9007199254740993,2)==4503599627370496 and S.predict_floor_div(-4611686018427387904,3)==-1537228672809129302

def test_extras(): assert S.predict_residual(5,9)==4 and S.predict_residual(-3,4)==7 and S.predict_residual(9007199254740993,9007199254740992)==1 and S.predict_residual_total([10,20],[7,25])==8 and S.predict_residual_total([],[])==0 and S.predict_projected(100,5,3)==115 and S.predict_projected(0,-2,4)==-8 and S.predict_projected(9007199254740993,1,1)==9007199254740994
def test_extras_length_guard():
    try: S.predict_residual_total([1,2],[1]); assert False
    except ValueError as e: assert str(e)=="prediction and measured lists must have equal length"
    try: S.predict_residual_total([1],[1,2]); assert False
    except ValueError as e: assert str(e)=="prediction and measured lists must have equal length"
