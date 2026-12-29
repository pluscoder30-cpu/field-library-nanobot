import pytest
import nanoblueprintcompiler as S

def test_compile_deterministic(): assert S.compile([1,1,1,0,7,9,9,3])==S.seal_program([1,1,1,0,7,9,9,3]) and S.seal_matches([1,1,1,0],S.compile([1,1,1,0])) is True
def test_count_total(): assert S.program_count([1,1,1,0,2,2,2,0])==2 and S.program_count([])==0 and S.program_total([1,2,3,4])==10
def test_validate_ok(): assert S.validate_program([3,5,9,9]) is True and S.validate_program([]) is True
def test_digit_zero_refused():
    with pytest.raises(ValueError, match="digit 0 refused"): S.compile([1,1,0,0])
def test_rung_zero_refused():
    with pytest.raises(ValueError, match="rung 0 refused"): S.compile([1,0,1,0])
def test_technique_outside():
    with pytest.raises(ValueError, match="technique outside law"): S.validate_program([8,1,1,0])
    with pytest.raises(ValueError, match="technique outside law"): S.validate_program([0,1,1,0])
def test_form_refused():
    with pytest.raises(ValueError, match="program form refused"): S.compile([1,1,1])
    with pytest.raises(ValueError, match="program form refused"): S.program_count([1,2])
def test_rung_digit_outside():
    with pytest.raises(ValueError, match="rung outside law"): S.validate_program([1,10,1,0])
    with pytest.raises(ValueError, match="digit outside law"): S.validate_program([1,1,10,0])
    with pytest.raises(ValueError, match="rung outside law"): S.validate_program([1,-1,1,0])
def test_quorum(): assert S.quorum_gate([5618,9000]) is True and S.quorum_gate([5618,5617]) is False and S.quorum_gate([]) is False and S.quorum_count([5617,5618,5619])==2
def test_dose_account(): assert S.dose_balanced(100,60,40) is True and S.dose_balanced(100,60,30) is False and S.dose_owed(100,60)==40 and S.dose_owed(0,0)==0
def test_gate_and_order(): assert S.gate_passes(5618) is True and S.gate_passes(5617) is False; S.program_total([1]); assert S.last_call_ordered() is True
def test_compile_large_value_seal(): assert S.compile([1,1,1,9007199254740993])==S.seal_program([1,1,1,9007199254740993]) and S.seal_matches([1,1,1,9007199254740993],S.compile([1,1,1,9007199254740993])) is True and S.seal_matches([1,1,1,9007199254740992],S.compile([1,1,1,9007199254740993])) is False and S.compile([1,1,1,9007199254740993])!=S.compile([1,1,1,9007199254740992])
def test_total_dose_past_float_span(): assert S.program_total([9007199254740993,1])==9007199254740994 and S.program_total([1152921504606846976,1])==1152921504606846977 and S.dose_owed(9007199254740993,1)==9007199254740992 and S.dose_owed(1,9007199254740993)==-9007199254740992 and S.dose_balanced(9007199254740993,9007199254740992,1) is True and S.dose_balanced(9007199254740993,9007199254740993,1) is False
