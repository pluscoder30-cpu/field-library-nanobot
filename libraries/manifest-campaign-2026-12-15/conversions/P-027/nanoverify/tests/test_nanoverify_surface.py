
import nanoverify as S
SPEC=S.spec_seal([100,200,300,400])
def test_spec_sealed_before_execution(): assert SPEC["sealed"] is True and SPEC["lines"]==[100,200,300,400]
def test_done_compare_all_held(): assert S.done_compare(SPEC,[100,200,300,400])==["held","held","held","held"]
def test_one_line_off_fails_that_line_only():
    r=S.done_compare(SPEC,[100,200,999,400]); assert r==["held","held","failed","held"] and r.count("failed")==1
def test_strained_within_bound(): assert S.line_grade(100,103)=="strained" and S.line_grade(100,100)=="held" and S.line_grade(100,200)=="failed"
def test_no_sealed_spec_refuses_close():
    r=S.close_refuse(None,[100,200]); assert r["closed"] is False
def test_close_with_spec_compares():
    r=S.close_refuse(SPEC,[100,200,300,400]); assert r["closed"] is True and r["comparison"]==["held"]*4
def test_argument_check_reads_back_against_brief():
    assert S.argument_check([1,2,3],[1,2,3]) is True and S.argument_check([1,2,3],[1,2,4]) is False
def test_determinism_and_order():
    assert S.spec_seal([1,2])["hash"]==S.spec_seal([1,2])["hash"]
    S.spec_seal([1]); assert S.last_call_ordered() is True
def test_spec_seal_hash_matches_reference_byte_form():
    import hashlib; assert S.spec_seal([100,200])["hash"]==hashlib.sha256(repr([100,200]).encode()).hexdigest()
def test_spec_seal_hash_matches_reference_byte_form_longer_plan():
    import hashlib; assert S.spec_seal([100,200,300,400])["hash"]==hashlib.sha256(repr([100,200,300,400]).encode()).hexdigest()
def test_spec_seal_empty_plan_hash_agrees():
    import hashlib; assert S.spec_seal([])["hash"]==hashlib.sha256(repr([]).encode()).hexdigest()
