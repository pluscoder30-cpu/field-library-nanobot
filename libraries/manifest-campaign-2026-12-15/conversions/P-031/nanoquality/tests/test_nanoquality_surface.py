import nanoquality as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_dimension(): assert S.quality_dimension(5618,5618)==1 and S.quality_dimension(5617,5618)==0 and S.quality_dimension(9000,5618)==1
def test_frame_weakest(): assert S.quality_frame([9000,6000,7000],[5618,5618,5618])==382 and S.quality_frame([100,50],[100,100])==-50 and S.quality_frame([5],[5])==0
def test_grade_overall(): assert S.quality_grade([9000,6000,100],[5618,5618,5618])==2 and S.quality_overall([9000,6000],[5618,5618])==1 and S.quality_overall([9000,100],[5618,5618])==0 and S.quality_grade([],[])==0
def test_length_first():
    try: S.quality_grade([1,2],[1]); assert False
    except ValueError as e: assert str(e)=="quality length mismatch refused: scores 2 bars 1"
def test_bar_refusal():
    try: S.quality_dimension(1,-1); assert False
    except ValueError as e: assert str(e)=="quality bar must not be negative"
def test_mean_floor(): assert S.quality_mean([10,20,25])==18 and S.quality_mean([-7,0,0])==-3 and S.quality_mean([7])==7
def test_mean_empty():
    try: S.quality_mean([]); assert False
    except ValueError as e: assert str(e)=="quality mean of empty record refused"
    try: S.quality_frame([],[]); assert False
    except ValueError as e: assert str(e)=="quality frame of empty record refused"
def test_absent(): assert S.quality_absent([100,-1,200,-5])==2 and S.quality_absent([])==0 and S.quality_absent([0,1])==0
def test_seal_determinism(): s=S.quality_seal([9000,6000]); assert S.seal_matches([9000,6000],s) is True and S.seal_matches([9000],s) is False and S.quality_deterministic([1,2,3]) is True
def test_order(): S.quality_dimension(1,1); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.quality_frame([9007199254740993],[9007199254740992])==1 and S.quality_frame([9007199254740992],[9007199254740993])==-1 and S.quality_grade([9007199254740993,9007199254740992],[9007199254740993,9007199254740993])==1 and S.quality_dimension(9007199254740993,9007199254740992)==1 and S.quality_mean([9007199254740993,9007199254740993])==9007199254740993 and S.quality_mean([-9007199254740993,0])==-4503599627370497
def test_seal_past_float_span(): assert S.quality_seal([9007199254740993])=="ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44" and S.seal_matches([9007199254740992],"ee825a6b803b8c559f4ee311b23736dbc4b315351ce4b34ff75df0228b589b44") is False
