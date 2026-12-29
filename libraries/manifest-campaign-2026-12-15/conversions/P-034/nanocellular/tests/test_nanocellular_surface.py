import nanocellular as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800])==1 and S.first_gated([])==-1
def test_voxel(): assert S.voxel_total([3,4,5])==60 and S.voxel_total([0,4,5])==0 and S.voxel_total([10,10,10])==1000
def test_voxel_bad():
    try: S.voxel_total([3,4]); assert False
    except ValueError as e: assert str(e)=="grid dimensions must be three"
    try: S.voxel_total([3,-1,5]); assert False
    except ValueError as e: assert str(e)=="grid dimension must not be negative"
def test_boundary(): assert S.boundary_count([3,4,5])==54 and S.boundary_count([2,2,2])==8 and S.boundary_count([5,5,5])==98
def test_boundary_bad():
    try: S.boundary_count([0,4,5]); assert False
    except ValueError as e: assert str(e)=="grid dimension must be positive"
def test_cap(): assert S.cap_check(6000000) is True and S.cap_check(6000001) is False and S.cap_check(5740566) is True
def test_cap_negative():
    try: S.cap_check(-1); assert False
    except ValueError as e: assert str(e)=="voxel count must not be negative"
def test_agents(): assert S.agent_total([100,176])==276 and S.agent_mean_floor([10,20,25])==18 and S.agent_mean_floor([-5,2])==-2 and S.agent_max([3,9,4])==9
def test_agents_empty():
    try: S.agent_mean_floor([]); assert False
    except ValueError as e: assert str(e)=="agent counts must not be empty"
def test_subfloor(): assert S.subfloor_count([618033,618034,900000])==1 and S.subfloor_count([])==0
def test_interact(): assert S.interact_score(10,21)==15 and S.interact_score(-5,2)==-2 and S.interact_delta(100,30)==70
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False
def test_order(): S.agent_total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.agent_total([9007199254740993,1])==9007199254740994 and S.interact_score(9007199254740993,9007199254740993)==9007199254740993 and S.agent_max([9007199254740992,9007199254740993])==9007199254740993 and S.voxel_total([2097152,2097152,2])==8796093022208
def test_seal_past_float_span(): assert S.record_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"

def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
