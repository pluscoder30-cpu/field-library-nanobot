import nanoworld as S

def test_gate_boundary(): assert S.gate_passes(561799) is False and S.gate_passes(561800) is True and S.gate_passes(561801) is True
def test_count_first_gated(): assert S.count_gated([561799,561800,561801])==2 and S.first_gated([100])==-1 and S.first_gated([])==-1
def test_total_mean(): assert S.total([5,10,-3])==12 and S.mean_floor([10,20,25])==18 and S.mean_floor([-5,2])==-2
def test_extrema(): assert S.max_value([5,10,-3])==10 and S.min_value([5,10,-3])==-3
def test_empty_mean():
    try: S.mean_floor([]); assert False
    except ValueError as e: assert str(e)=="world values must not be empty"
def test_seal(): s=S.record_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False and S.pair_seal_matches([1,2,3],[],s) is False
def test_order(): S.total([1]); assert S.last_call_ordered() is True
def test_past_float_span(): assert S.total([9007199254740993,1])==9007199254740994 and S.max_value([9007199254740992,9007199254740993])==9007199254740993 and S.mean_floor([9007199254740993,9007199254740993])==9007199254740993 and S.min_value([9007199254740993,9007199254740992])==9007199254740992
def test_seal_past_float_span():
    import hashlib
    exp=hashlib.sha256(repr([9007199254740993]).encode()).hexdigest()
    assert S.record_seal([9007199254740993])==exp and S.seal_matches([9007199254740992],exp) is False
def test_division_road_by_zero():
    div = getattr(S, "_div", None)
    for a in (0,1,-5618,9007199254740993,4611686018427387904):
        try:
            div(a,0) if div is not None else a//0
            assert False
        except ZeroDivisionError as e: assert str(e)=="integer division or modulo by zero"
def test_negative_floor_division(): assert S.mean_floor([-5618,0])==-2809 and S.mean_floor([-1,0])==-1

def test_stage(): assert S.stage_rank(1)==0 and S.stage_rank(5)==4 and S.stage_valid(1) is True and S.stage_valid(0) is False
def test_stage_refusal():
    try: S.stage_rank(0); assert False
    except ValueError as e: assert str(e)=="stage index starts at 1"
def test_agents(): assert S.agents_count([0,5,0,-3])==2 and S.agents_count([])==0
def test_standard(): s=S.standard_seal([5,10]); assert S.standard_matches([5,10],s) is True and S.standard_matches([5],s) is False
def test_reauthor(): assert S.reauthor_first_diff([1,2,3],[1,9,3])==1 and S.reauthor_first_diff([1,2],[1,2])==-1 and S.reauthor_first_diff([1,2],[1,2,3])==2 and S.reauthor_diff_count([1,2,3],[1,9,9])==2 and S.reauthor_diff_count([1,2],[1,2,3])==0
