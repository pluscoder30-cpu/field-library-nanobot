import nanocomplexity as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_total(): assert S.cost_total([5,10,-3])==12 and S.cost_total([])==0
def test_mean_floor(): assert S.cost_mean_floor([10,20,25])==18 and S.cost_mean_floor([-5,2])==-2 and S.cost_mean_floor([-7])==-7
def test_mean_empty():
    try: S.cost_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="cost values must not be empty"
def test_seal(): s=S.cost_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.cost_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.cost_total([1]); assert S.last_call_ordered() is True
def test_total_past_float_span(): assert S.cost_total([9007199254740993,1])==9007199254740993+1 and S.cost_total([9007199254740993,9007199254740992])==9007199254740993+9007199254740992 and S.cost_total([9007199254740993,-9007199254740993])==0
def test_seal_past_float_span(): assert S.cost_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.cost_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_max(): assert S.cost_max([5,10,-3])==10 and S.cost_max([-7])==-7
def test_max_empty():
    try: S.cost_max([]); assert False
    except ValueError as e: assert str(e)=="cost values must not be empty"
def test_account(): assert S.account_passes(100,100) is True and S.account_passes(101,100) is False and S.account_passes(0,0) is True
def test_account_budget_negative():
    try: S.account_passes(1,-1); assert False
    except ValueError as e: assert str(e)=="cost budget must not be negative"
def test_savings(): assert S.savings_value(100,30)==70 and S.savings_value(30,100)==-70
def test_per_unit(): assert S.cost_per_unit(100,3)==33 and S.cost_per_unit(-5,2)==-3 and S.cost_per_unit(-7,2)==-4 and S.cost_per_unit(7,1)==7
def test_per_unit_bad():
    try: S.cost_per_unit(1,0); assert False
    except ValueError as e: assert str(e)=="units must be positive"
    try: S.cost_per_unit(1,-2); assert False
    except ValueError as e: assert str(e)=="units must be positive"
def test_neighbours_past_float_span(): assert S.cost_per_unit(9007199254740993,1)==9007199254740993 and S.cost_max([9007199254740992,9007199254740993])==9007199254740993 and S.account_passes(9007199254740993,9007199254740992) is False and S.savings_value(9007199254740993,9007199254740992)==1

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
