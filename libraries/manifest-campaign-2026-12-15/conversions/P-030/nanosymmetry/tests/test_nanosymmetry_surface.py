import nanosymmetry as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_angle(): assert S.angle_milli(0)==0 and S.angle_milli(1)==137508 and S.angle_milli(2)==275016 and S.angle_milli(3)==52524
def test_angle_refusal():
    try: S.angle_milli(-1); assert False
    except ValueError as e: assert str(e)=="index must not be negative"
def test_unit(): assert S.unit_size([1,2,1,2])==2 and S.unit_size([5,5,5])==1 and S.unit_size([1,2,3])==3 and S.unit_size([])==0 and S.unit_size([7])==1
def test_unit_partial(): assert S.unit_size([1,2,1])==2 and S.unit_size([1,1,2,1,1,2])==3
def test_present(): assert S.symmetry_present([1,2,1,2]) is True and S.symmetry_present([1,2,3]) is False and S.symmetry_present([7]) is False and S.symmetry_present([]) is False
def test_repeat_count(): assert S.repeat_count([1,2,1,2])==2 and S.repeat_count([5,5,5])==3 and S.repeat_count([1,2,1])==2 and S.repeat_count([])==0
def test_break(): assert S.break_index([1,2,1,2],2)==-1 and S.break_index([1,2,1,9],2)==3 and S.break_index([1,2,3],1)==1 and S.break_index([],2)==-1
def test_break_refusal():
    for bad in (0,-2):
        try: S.break_index([1],bad); assert False
        except ValueError as e: assert str(e)=="period must be positive"
def test_seal(): s=S.symmetry_seal([1,2,1,2]); assert S.seal_matches([1,2,1,2],s) is True and S.seal_matches([1,2],s) is False
def test_order(): S.unit_size([1,1]); assert S.last_call_ordered() is True
def test_unit_break_exact_past_float_span(): vals=[9007199254740993,9007199254740992,9007199254740993,9007199254740992]; assert S.unit_size(vals)==2 and S.repeat_count(vals)==2 and S.break_index(vals,1)==1 and S.break_index(vals,3)==3 and S.symmetry_present(vals) is True
def test_angle_exact_past_float_span(): assert S.angle_milli(1152921504606846976)==215808 and S.angle_milli(9007199254740993)==105444
def test_seal_exact_past_float_span(): vals=[9007199254740993,9007199254740992,9007199254740993,9007199254740992]; assert S.symmetry_seal(vals)=="d62ff376c0ef7b4584fb7b1ff1daa9593201e1900a6b003918bf5a7e3dda1af5" and S.seal_matches(vals,"d62ff376c0ef7b4584fb7b1ff1daa9593201e1900a6b003918bf5a7e3dda1af5") is True and S.seal_matches([9007199254740993],"d62ff376c0ef7b4584fb7b1ff1daa9593201e1900a6b003918bf5a7e3dda1af5") is False
