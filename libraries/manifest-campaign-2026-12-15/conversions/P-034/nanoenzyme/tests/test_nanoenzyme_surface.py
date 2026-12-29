import nanoenzyme as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True
def test_count_first_gated(): assert S.count_gated([561799,561800,561801])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_rates(): assert S.rate_total([5,10,-3])==12 and S.rate_mean_floor([10,20,25])==18 and S.rate_mean_floor([-5,2])==-2 and S.rate_max([3,9,4])==9
def test_rates_empty():
    try: S.rate_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="rates must not be empty"
def test_coast(): assert S.coast_check(100,200)==1 and S.coast_check(200,200)==0 and S.coast_check(300,200)==0
def test_coast_bad_gamma():
    try: S.coast_check(1,0); assert False
    except ValueError as e: assert str(e)=="gamma must be positive"
    try: S.gamma_crossings([1],-1); assert False
    except ValueError as e: assert str(e)=="gamma must be positive"
def test_crossings(): assert S.gamma_crossings([100,200,50],200)==2 and S.first_crossing([500,100],200)==1 and S.first_crossing([500],200)==-1 and S.first_crossing([],200)==-1
def test_saturate(): assert S.saturate(500,300)==300 and S.saturate(200,300)==200 and S.saturate(-5,300)==-5
def test_saturate_bad():
    try: S.saturate(1,-1); assert False
    except ValueError as e: assert str(e)=="saturation cap must not be negative"
def test_inhibit(): assert S.inhibit(2000000,500000)==1000000 and S.inhibit(1000000,0)==0 and S.inhibit(-2000000,500000)==-1000000
def test_inhibit_bad():
    try: S.inhibit(1,-1); assert False
    except ValueError as e: assert str(e)=="inhibition factor must not be negative"
def test_species(): assert S.species_total([8374])==8374 and S.species_total([8000,374])==8374 and S.kinetics_delta(500000,700000)==200000
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False
def test_order(): S.rate_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.rate_total([9007199254740993,1])==9007199254740994 and S.inhibit(9007199254740993,1000000)==9007199254740993 and S.rate_max([9007199254740992,9007199254740993])==9007199254740993 and S.saturate(9007199254740993,9007199254740992)==9007199254740992
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
