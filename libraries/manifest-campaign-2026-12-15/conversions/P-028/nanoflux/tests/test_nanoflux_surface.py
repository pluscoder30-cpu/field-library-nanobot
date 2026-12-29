import nanoflux as S
def test_count_total_duplicates(): assert S.flux_count([5,5,5])==3 and S.flux_total([5,5,5])==15 and S.flux_total([])==0
def test_extrema_empty_ties(): assert S.max_flow([9,9,1])==9 and S.min_flow([1,1,9])==1 and S.max_flow([])==0
def test_balance_unequal(): assert S.balance_difference([10,20],[5])==25 and S.balance_difference([5],[10,20])==-25 and S.balance_difference([],[])==0
def test_balance_reading_ground(): assert S.balance_reading([10],[10])==618 and S.balance_reading([10,10],[20])==618 and S.balance_reading([30],[10])==20
def test_carry_grounded(): assert S.carry_grounded([])==618 and S.carry_grounded([100])==718 and S.carry_grounded([0])==618
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True and S.count_gated([5618,5617])==1
def test_register_stages(): assert S.register_stage(0)=="degenerate" and S.register_stage(1)=="field-carried" and S.register_stage(2)=="quantized"
def test_register_bad_code():
    try:
        S.register_stage(3); assert False
    except ValueError: pass
    try:
        S.register_stage(-1); assert False
    except ValueError: pass
def test_order(): S.flux_count([1]); assert S.last_call_ordered() is True
