import nanoselfmodel as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.adopter_count([5618,100])==1
def test_has_capability(): assert S.has_capability([1,2,3],2) is True and S.has_capability([1,2,3],9) is False and S.has_capability([],1) is False
def test_capability_count(): assert S.capability_count([2,2,3,2],2)==3 and S.capability_count([1],9)==0 and S.capability_count([],1)==0
def test_total(): assert S.capability_total([1,2,3])==6 and S.capability_total([])==0
def test_assign_check(): assert S.assign_check([1,2,3],3) is True
def test_assign_refused():
    try: S.assign_check([1,2,3],9); assert False
    except ValueError as e: assert str(e)=="task outside declared capability refused"
    try: S.assign_check([],1); assert False
    except ValueError as e: assert str(e)=="task outside declared capability refused"
def test_absent(): assert S.absent_listed([7,8],8) is True and S.absent_listed([7,8],1) is False and S.absent_listed([],1) is False
def test_duplicates(): assert S.capability_count([5,5,5,5],5)==4 and S.has_capability([5,5],5) is True
def test_seal(): s=S.selfmodel_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.selfmodel_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([1,2],[4],s) is False
def test_order(): S.capability_total([1]); assert S.last_call_ordered() is True
def test_capability_past_float_span(): assert S.has_capability([9007199254740993],9007199254740993) is True and S.has_capability([9007199254740992],9007199254740993) is False and S.capability_count([9007199254740993,9007199254740992,9007199254740993],9007199254740993)==2 and S.assign_check([9007199254740993],9007199254740993) is True
def test_total_past_float_span(): assert S.capability_total([9007199254740993,1])==9007199254740993+1
def test_seal_past_float_span(): assert S.selfmodel_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.selfmodel_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
