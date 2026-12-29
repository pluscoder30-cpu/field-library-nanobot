import nanocollision as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_overlap(): assert S.overlap_amount(0,10,15,10)==5 and S.overlap_amount(0,10,25,10)==0 and S.overlap_amount(0,10,20,10)==0 and S.overlap_amount(5,5,5,5)==10
def test_overlap_refusal():
    try: S.overlap_amount(0,-1,10,5); assert False
    except ValueError as e: assert str(e)=="radius must not be negative"
def test_scan(): assert S.collision_scan([0,15,100],[10,10,5])==[5] and S.collision_count([0,15,100],[10,10,5])==1 and S.collision_total([0,15,100],[10,10,5])==5 and S.collision_scan([],[])==[]
def test_scan_length_first():
    try: S.collision_scan([0,1],[10]); assert False
    except ValueError as e: assert str(e)=="centers and radii lengths must match"
def test_first_collision(): assert S.first_collision([0,100,105],[10,10,10])==1 and S.first_collision([0,100],[10,10])==-1
def test_refuse():
    try: S.collision_refuse(0,10,15,10); assert False
    except ValueError as e: assert str(e)=="collision refused: unintended overlap"
    assert S.collision_refuse(0,10,25,10) is True
def test_contact(): assert S.contact_record(0,10,15,10,1)==5 and S.contact_record(0,10,25,10,1)==0 and S.contact_record(0,10,25,10,0)==0
def test_contact_undeclared_refused():
    try: S.contact_record(0,10,15,10,0); assert False
    except ValueError as e: assert str(e)=="collision refused: unintended overlap"
    try: S.contact_record(0,10,15,10,2); assert False
    except ValueError as e: assert str(e)=="contact declaration must be 0 or 1"
def test_seal(): s=S.collision_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_order(): S.overlap_amount(0,1,5,1); assert S.last_call_ordered() is True
def test_overlap_past_float_span(): assert S.overlap_amount(9007199254740993,10,9007199254740992,10)==19 and S.overlap_amount(9007199254740992,10,9007199254740993,10)==19 and S.overlap_amount(9007199254740993,5,9007199254740993,5)==10 and S.collision_total([9007199254740993,9007199254740992],[10,10])==19
def test_scan_distinct_neighbours(): assert S.collision_scan([9007199254740992,9007199254740993],[1,1])==[1] and S.collision_scan([9007199254740992,9007199254740994],[1,1])==[]
def test_seal_past_float_span(): assert S.collision_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
