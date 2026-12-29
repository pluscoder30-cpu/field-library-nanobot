import nanohomeostasis as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800])==1 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_setpoints(): assert S.target_of(1)==950000 and S.floor_of(1)==618034 and S.crit_of(1)==563263 and S.target_of(3)==900000
def test_setpoints_absent():
    try: S.target_of(99); assert False
    except ValueError as e: assert str(e)=="system absent from the declared set points"
def test_correction(): assert S.correction(618034,950000)==331966 and S.correction(950000,618034)==-331966
def test_carry(): assert S.carry_after(618034,0)==618034 and S.carry_after(618034,776)==827708 and S.carry_after(950000,10)==950000
def test_carry_bad():
    try: S.carry_after(618034,-1); assert False
    except ValueError as e: assert str(e)=="carry cycles must not be negative"
    try: S.carry_after(-1,5); assert False
    except ValueError as e: assert str(e)=="carry state must not be negative"
def test_coast(): assert S.coast_check(100,200)==1 and S.coast_check(200,200)==0
def test_coast_bad():
    try: S.coast_check(1,0); assert False
    except ValueError as e: assert str(e)=="gamma must be positive"
def test_governor(): assert S.governor_read(563262)==0 and S.governor_read(563263)==1 and S.governor_read(949999)==1 and S.governor_read(950000)==2 and S.governor_read(0)==0
def test_crossings(): assert S.crossing_count([563263,563262,950000],563263)==2 and S.crossing_count([],5)==0
def test_states(): assert S.state_total([5,10,-3])==12 and S.state_mean_floor([10,20,25])==18 and S.state_mean_floor([-5,2])==-2
def test_states_empty():
    try: S.state_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="states must not be empty"
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.state_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.state_total([9007199254740993,1])==9007199254740994 and S.correction(9007199254740992,9007199254740993)==1 and S.state_mean_floor([9007199254740993,9007199254740993])==9007199254740993 and S.crossing_count([9007199254740993],9007199254740992)==1
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
