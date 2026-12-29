import nanoinvariant as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_props(): assert S.invariant_props([3,1,4])==(3,8,4,1) and S.invariant_props([])==(0,0,0,0) and S.register_count([5,5])==2 and S.register_total([5,5])==10
def test_check_holds(): assert S.invariant_check([3,1,4],[4,1,3]) is True and S.invariant_check([],[]) is True
def test_check_lengths_first(): assert S.invariant_check([1,2],[1,2,0]) is False and S.invariant_check([1,2,0],[1,2]) is False and S.broken_invariant([1,2],[1,2,0])=="count"
def test_broken_names(): assert S.broken_invariant([1,2],[1,3])=="total" and S.broken_invariant([1,4],[2,3])=="max"
def test_broken_min(): assert S.broken_invariant([1,4,4],[2,3,4])=="min"
def test_broken_none(): assert S.broken_invariant([3,1,4],[4,1,3])=="" and S.broken_invariant([],[])==""
def test_ladder(): assert all(S.ladder_invariant_at(r)==40134946 for r in range(10))
def test_ladder_refusal():
    for bad in (-1,10):
        try: S.ladder_invariant_at(bad); assert False
        except ValueError as e: assert str(e)=="rung out of range"
def test_seal(): s=S.invariant_seal([3,1,4]); assert S.seal_matches([3,1,4],s) is True and S.seal_matches([3,1],s) is False
def test_order(): S.register_total([1]); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.invariant_check([9007199254740993],[9007199254740992]) is False and S.broken_invariant([9007199254740993],[9007199254740992])=="total" and S.broken_invariant([9007199254740992],[9007199254740993])=="total" and S.invariant_check([9007199254740993],[9007199254740993]) is True and S.broken_invariant([9007199254740993],[9007199254740993])==""
def test_totals_past_float_span(): assert S.register_total([9007199254740993])==9007199254740993 and S.register_total([9007199254740993,9007199254740992])==18014398509481985 and S.invariant_props([9007199254740993])==(1,9007199254740993,9007199254740993,9007199254740993) and S.register_total([1152921504606846976])==1152921504606846976 and S.register_total([-9007199254740993,9007199254740992])==-1 and S.invariant_props([1152921504606846976,9007199254740993])==(2,1161928703861587969,1152921504606846976,9007199254740993)
def test_seal_past_float_span(): assert S.invariant_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],S.invariant_seal([9007199254740993])) is True and S.seal_matches([9007199254740992],S.invariant_seal([9007199254740993])) is False
