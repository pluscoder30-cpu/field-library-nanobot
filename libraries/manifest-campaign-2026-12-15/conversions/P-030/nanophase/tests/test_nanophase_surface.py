import nanophase as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_phase_state(): assert S.phase_state(100,200)==1 and S.phase_state(200,200)==2 and S.phase_state(300,200)==2 and S.phase_state(0,1)==1
def test_phase_refusal():
    try: S.phase_state(100,-1); assert False
    except ValueError as e: assert str(e)=="transition line must not be negative"
def test_record(): assert S.transition_record(100,300,200)==1 and S.transition_record(300,100,200)==-1 and S.transition_record(100,150,200)==0 and S.transition_record(200,200,200)==0
def test_watch(): assert S.transition_watch([100,300,100,300],200)==3 and S.transition_watch([100,150],200)==0 and S.transition_watch([],200)==0 and S.transition_watch([300],200)==0
def test_first_crossing(): assert S.first_crossing([100,150,300],200)==2 and S.first_crossing([100,150],200)==-1 and S.first_crossing([],200)==-1
def test_watch_refusal():
    for fn in (S.transition_watch,S.first_crossing):
        try: fn([1,2],-5); assert False
        except ValueError as e: assert str(e)=="transition line must not be negative"
def test_ground(): assert S.ground_reading(0)==382 and S.ground_reading(500)==500 and S.ground_reading(-3)==-3
def test_seal(): s=S.phase_seal([100,300]); assert S.seal_matches([100,300],s) is True and S.seal_matches([100],s) is False
def test_order(): S.phase_state(1,2); assert S.last_call_ordered() is True
def test_ground_past_float_span(): assert S.ground_reading(9007199254740993)==9007199254740993 and S.ground_reading(1152921504606846976)==1152921504606846976 and S.ground_reading(-9007199254740993)==-9007199254740993 and S.ground_reading(0)==382
def test_phase_past_float_span(): assert S.phase_state(9007199254740993,9007199254740994)==1 and S.phase_state(9007199254740994,9007199254740993)==2 and S.transition_watch([9007199254740992,9007199254740993],9007199254740993)==1 and S.first_crossing([9007199254740992,9007199254740993],9007199254740993)==1 and S.transition_record(9007199254740992,9007199254740993,9007199254740993)==1
def test_seal_past_float_span(): assert S.phase_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],S.phase_seal([9007199254740993])) is True and S.seal_matches([9007199254740992],S.phase_seal([9007199254740993])) is False
