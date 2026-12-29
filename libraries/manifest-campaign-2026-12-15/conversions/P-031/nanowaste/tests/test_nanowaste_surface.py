import nanowaste as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_open_book(): assert S.waste_open(1000)==1000 and S.waste_book(100,50)==150 and S.waste_book(0,0)==0
def test_book_refusals():
    try: S.waste_book(0,-1); assert False
    except ValueError as e: assert str(e)=="waste flow must not be negative"
    try: S.waste_open(-5); assert False
    except ValueError as e: assert str(e)=="feedstock must not be negative"
def test_total_count(): assert S.waste_total([10,20,30])==60 and S.waste_total([])==0 and S.waste_count([10,20])==2
def test_remainder(): assert S.waste_remainder(1000,750)==250 and S.waste_remainder(100,100)==0
def test_remainder_refusal():
    try: S.waste_remainder(100,101); assert False
    except ValueError as e: assert str(e)=="structure exceeds feedstock refused"
def test_balance_close(): assert S.waste_balance(1000,750,250)==0 and S.waste_balanced(1000,750,250) is True and S.waste_balanced(1000,750,200) is False and S.waste_close(1000,750,250) is True and S.waste_balance(100,200,0)==-100
def test_close_refusal():
    try: S.waste_close(1000,750,200); assert False
    except ValueError as e: assert str(e)=="waste close refused: balance 50"
def test_seal(): s=S.waste_seal([1000,250]); assert S.seal_matches([1000,250],s) is True and S.seal_matches([1000],s) is False
def test_order(): S.waste_open(1); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.waste_book(9007199254740992,1)==9007199254740993 and S.waste_total([9007199254740993,9007199254740992])==18014398509481985 and S.waste_remainder(9007199254740993,9007199254740992)==1 and S.waste_balance(9007199254740993,9007199254740992,1)==0 and S.waste_balanced(1152921504606846976,1152921504606846975,1) is True
def test_close_refusal_past_float_span():
    try: S.waste_close(9007199254740993,0,9007199254740992); assert False
    except ValueError as e: assert str(e)=="waste close refused: balance 1"
def test_seal_past_float_span(): assert S.waste_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
