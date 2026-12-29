import nanocompatibility as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_score(): assert S.compat_score(1000,792,1)==396 and S.compat_score(1000,1000,0)==1000 and S.compat_score(721,1000,2)==240 and S.compat_score(500,900,3)==125
def test_score_refusals():
    for args,msg in [((100,100,-1),"distance must not be negative"),((-1,100,0),"component value must not be negative"),((100,-5,0),"component value must not be negative")]:
        try: S.compat_score(*args); assert False
        except ValueError as e: assert str(e)==msg
def test_check(): assert S.compat_check(1000,792,792) is True and S.compat_check(1000,792,793) is False and S.compat_check(0,0,0) is True
def test_matrix_count(): assert S.compat_matrix([1000,1000,100],500)==[1,0,0] and S.compat_count([1000,1000,100],500)==1 and S.compat_matrix([],500)==[] and S.compat_matrix([1000],500)==[]
def test_pairs(): assert S.compat_pairs([1,2,3,4])==6 and S.compat_pairs([])==0 and S.compat_pairs([1])==0 and S.compat_pairs([1,2])==1
def test_thirteen_pair_set(): vals=[1000]*5; assert S.compat_pairs(vals)==10 and S.compat_count(vals,500)==4 and S.compat_count(vals,250)==9
def test_refuse():
    try: S.compat_refuse(100,50,100); assert False
    except ValueError as e: assert str(e)=="incompatible join refused: score 50 required 100"
    assert S.compat_refuse(100,100,100) is True
def test_required_refusal():
    try: S.compat_check(1,1,-1); assert False
    except ValueError as e: assert str(e)=="required score must not be negative"
def test_seal(): s=S.compat_seal([396,240]); assert S.seal_matches([396,240],s) is True and S.seal_matches([396],s) is False
def test_order(): S.compat_pairs([1,2]); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.compat_score(9007199254740993,9007199254740992,0)==9007199254740992 and S.compat_score(1152921504606846976,9007199254740993,1000000)==9007190247 and S.compat_check(9007199254740993,9007199254740993,9007199254740993) is True and S.compat_check(9007199254740992,9007199254740993,9007199254740993) is False
def test_refuse_past_float_span():
    try: S.compat_refuse(9007199254740992,9007199254740992,9007199254740993); assert False
    except ValueError as e: assert str(e)=="incompatible join refused: score 9007199254740992 required 9007199254740993"
def test_seal_past_float_span(): assert S.compat_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
