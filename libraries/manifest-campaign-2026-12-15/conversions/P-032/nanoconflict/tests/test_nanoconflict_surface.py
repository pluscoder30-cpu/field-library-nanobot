import nanoconflict as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_conflict_first(): assert S.conflict_first([1,2,3],[1,2,3])==-1 and S.conflict_first([1,2,3],[1,9,3])==1 and S.conflict_first([1,2],[1,2,3])==2 and S.conflict_first([],[1])==0
def test_conflict_count(): assert S.conflict_count([1,2,3],[1,9,8])==2 and S.conflict_count([1,2],[1,2,9])==0 and S.agreement_count([1,2,3],[1,9,3])==2 and S.agreement_count([],[])==0
def test_dissent(): assert S.dissent_amount(3,10)==7 and S.dissent_amount(10,10)==0 and S.dissent_amount(0,5)==5
def test_dissent_errors():
    try: S.dissent_amount(11,10); assert False
    except ValueError as e: assert str(e)=="agreeing count must not exceed roster"
    try: S.dissent_amount(0,-1); assert False
    except ValueError as e: assert str(e)=="roster must not be negative"
    try: S.dissent_amount(-1,10); assert False
    except ValueError as e: assert str(e)=="agreeing count must not be negative"
def test_carrier_no_conflict(): assert S.carrier_conflict(5,6) is False
def test_carrier_conflict():
    try: S.carrier_conflict(5,5); assert False
    except ValueError as e: assert str(e)=="conflict sealed at issue: two instructions to one carrier"
def test_seal(): s=S.conflict_seal([5,10]); assert S.seal_matches([5,10],s) is True and S.seal_matches([5],s) is False
def test_pair_seal(): s=S.conflict_pair_seal([1,2],[3]); assert S.pair_seal_matches([1,2],[3],s) is True and S.pair_seal_matches([3],[1,2],s) is False
def test_order(): S.conflict_count([1],[1]); assert S.last_call_ordered() is True
def test_conflict_past_float_span(): assert S.conflict_first([9007199254740993,9007199254740992],[9007199254740993,9007199254740993])==1 and S.conflict_count([9007199254740993,9007199254740993],[9007199254740992,9007199254740993])==1 and S.agreement_count([9007199254740993,9007199254740992],[9007199254740993,9007199254740993])==1 and S.carrier_conflict(9007199254740992,9007199254740993) is False
def test_dissent_past_float_span(): assert S.dissent_amount(9007199254740992,9007199254740993)==1 and S.dissent_amount(0,9007199254740993)==9007199254740993
def test_carrier_conflict_past_float_span():
    try: S.carrier_conflict(9007199254740993,9007199254740993); assert False
    except ValueError as e: assert str(e)=="conflict sealed at issue: two instructions to one carrier"
def test_seal_past_float_span(): assert S.conflict_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False and S.conflict_pair_seal([9007199254740993],[1])=="ba21c506768c8573b27b8c29a64c3b4ea6e5ffd124132092497b98ea7a6ad939"
