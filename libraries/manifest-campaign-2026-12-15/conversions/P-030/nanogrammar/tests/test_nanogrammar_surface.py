import nanogrammar as S
def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_parse(): assert S.parse("1-2-3")==[1,2,3] and S.parse("0")==[0] and S.parse("10-20")==[10,20]
def test_express_roundtrip(): assert S.express([1,2,3])=="1-2-3" and S.parse(S.express([4,5,6]))==[4,5,6] and S.express(S.parse("7-8"))=="7-8" and S.express([])==""
def test_parse_refusals():
    for text,msg in [("","grammar cannot say an empty arrangement"),("1-x-3","unsayable token: x"),("1--3","unsayable token: "),("a","unsayable token: a")]:
        try: S.parse(text); assert False
        except ValueError as e: assert str(e)==msg
def test_express_refusal():
    try: S.express([1,-2]); assert False
    except ValueError as e: assert str(e)=="arrangement values must not be negative"
def test_transform(): assert S.transform([1,2,3],1)==[2,3,4] and S.transform([1,2,3],2)==[2,4,6] and S.transform([1,2,3],3)==[3,2,1] and S.transform([],1)==[]
def test_transform_refusal():
    for bad in (0,4,-1):
        try: S.transform([1],bad); assert False
        except ValueError as e: assert str(e)=="unknown transform rule"
def test_dialects(): assert S.dialect_id("recipe")==1 and S.dialect_id("growth")==2 and S.dialect_id("packet")==3
def test_dialect_refusal():
    try: S.dialect_id("other"); assert False
    except ValueError as e: assert str(e)=="unknown dialect: other"
def test_scale(): assert [S.scale_milli(i) for i in range(6)]==[1000,618,382,1000,618,382]
def test_scale_refusal():
    try: S.scale_milli(-1); assert False
    except ValueError as e: assert str(e)=="index must not be negative"
def test_count_total_seal(): assert S.arrangement_count([5,5])==2 and S.arrangement_total([5,5])==10 and S.seal_matches([1,2],S.grammar_seal([1,2])) is True and S.seal_matches([1],S.grammar_seal([1,2])) is False
def test_order(): S.arrangement_total([1]); assert S.last_call_ordered() is True
def test_parse_express_exact_past_float_span(): assert S.parse("9007199254740993")==[9007199254740993] and S.express([9007199254740993])=="9007199254740993" and S.express(S.parse("9007199254740993-5"))=="9007199254740993-5" and S.parse(S.express([1152921504606846976]))==[1152921504606846976] and S.parse("1152921504606846976")==[1152921504606846976]
def test_total_transform_exact_past_float_span(): assert S.arrangement_total([9007199254740993])==9007199254740993 and S.transform([9007199254740992,5],1)==[9007199254740993,6] and S.transform([9007199254740993],2)==[18014398509481986]
def test_seal_exact_past_float_span(): assert S.grammar_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740993],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is True and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
