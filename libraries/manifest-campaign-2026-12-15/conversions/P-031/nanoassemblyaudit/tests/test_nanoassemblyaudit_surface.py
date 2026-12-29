import nanoassemblyaudit as S

def test_gate_boundary(): assert S.gate_passes(5617) is False and S.gate_passes(5618) is True and S.gate_passes(5619) is True
def test_count_first_gated(): assert S.count_gated([5617,5618,5619])==2 and S.first_gated([100])==-1
def test_open(): assert S.audit_open([100,200,300],[100,200,300])==600 and S.audit_open([],[])==0
def test_deviations(): assert S.audit_deviations([100,200],[90,250])==[10,50] and S.audit_deviations([],[])==[] and S.audit_max_deviation([100,200],[90,250])==50 and S.audit_total_deviation([100,200],[90,250])==60
def test_run_findings(): assert S.audit_run([100,200,300],[100,250,300],10)==1 and S.audit_findings([100,200,300],[100,250,300],10)==[50] and S.audit_run([100],[100],0)==0
def test_passes(): assert S.audit_passes([100,200],[100,205],10) is True and S.audit_passes([100,200],[100,250],10) is False and S.audit_passes([],[],0) is True
def test_length_first():
    try: S.audit_run([1,2,3],[1,2],0); assert False
    except ValueError as e: assert str(e)=="audit length mismatch refused: spec 3 observed 2"
    try: S.audit_deviations([1],[1,2]); assert False
    except ValueError as e: assert str(e)=="audit length mismatch refused: spec 1 observed 2"
def test_bound_refusal():
    try: S.audit_run([1],[1],-1); assert False
    except ValueError as e: assert str(e)=="audit bound must not be negative"
def test_identical_ground(): assert S.audit_deviations([5618,9000],[5618,9000])==[0,0] and S.audit_total_deviation([5],[5])==0
def test_seal(): s=S.audit_seal([100,200],[100,250]); assert S.seal_matches([100,200],[100,250],s) is True and S.seal_matches([100,200],[100,251],s) is False
def test_order(): S.audit_open([1],[1]); assert S.last_call_ordered() is True
def test_exact_past_float_span(): assert S.audit_deviations([9007199254740993],[9007199254740992])==[1] and S.audit_deviations([9007199254740992],[9007199254740993])==[1] and S.audit_run([9007199254740993],[9007199254740992],0)==1 and S.audit_run([9007199254740993],[9007199254740992],1)==0 and S.audit_total_deviation([9007199254740993,9007199254740993],[0,0])==18014398509481986 and S.audit_max_deviation([1152921504606846976],[0])==1152921504606846976
def test_seal_past_float_span(): s=S.audit_seal([9007199254740993],[9007199254740992]); assert S.seal_matches([9007199254740993],[9007199254740992],s) is True and S.seal_matches([9007199254740992],[9007199254740992],s) is False and S.seal_matches([9007199254740993],[9007199254740993],s) is False
