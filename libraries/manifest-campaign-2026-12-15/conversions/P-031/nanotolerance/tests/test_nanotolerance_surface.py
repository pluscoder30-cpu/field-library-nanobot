import nanotolerance as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_declare(): assert S.tolerance_declare(10,1)==10 and S.tolerance_declare(0,3)==0
def test_declare_refusals():
    try: S.tolerance_declare(10,0); assert False
    except ValueError as e: assert str(e)=="tolerance bound without source refused"
    try: S.tolerance_declare(-1,1); assert False
    except ValueError as e: assert str(e)=="tolerance bound must not be negative"
def test_deviation(): assert S.tolerance_deviation(105,100)==5 and S.tolerance_deviation(95,100)==5 and S.tolerance_deviation(100,100)==0
def test_check_bounds(): assert S.tolerance_check(110,100,10)==1 and S.tolerance_check(111,100,10)==0 and S.tolerance_check(90,100,10)==1 and S.tolerance_check(-5,0,10)==1
def test_margin_excess(): assert S.tolerance_margin(105,100,10)==5 and S.tolerance_margin(115,100,10)==-5 and S.tolerance_excess(115,100,10)==5 and S.tolerance_excess(105,100,10)==0
def test_carry(): assert S.tolerance_carry(2700,2700)==2700
def test_carry_refused():
    try: S.tolerance_carry(2700,2699); assert False
    except ValueError as e: assert str(e)=="tolerance carry refused: declared 2700 carried 2699"
def test_check_many(): assert S.check_many([100,105,120,95],100,10)==3 and S.check_many([],100,10)==0 and S.first_outside([100,120,130],100,10)==1 and S.first_outside([100,105],100,10)==-1
def test_seal(): s=S.tolerance_seal([10,100]); assert S.seal_matches([10,100],s) is True and S.seal_matches([10],s) is False
def test_order(): S.tolerance_check(100,100,10); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.tolerance_deviation(9007199254740993,9007199254740992)==1 and S.tolerance_deviation(9007199254740992,9007199254740993)==1 and S.tolerance_check(9007199254740993,9007199254740992,1)==1 and S.tolerance_check(9007199254740993,9007199254740992,0)==0 and S.tolerance_margin(9007199254740993,0,9007199254740993)==0
def test_carry_past_float_span():
    try: S.tolerance_carry(9007199254740993,9007199254740992); assert False
    except ValueError as e: assert str(e)=="tolerance carry refused: declared 9007199254740993 carried 9007199254740992"
def test_seal_past_float_span(): assert S.tolerance_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
