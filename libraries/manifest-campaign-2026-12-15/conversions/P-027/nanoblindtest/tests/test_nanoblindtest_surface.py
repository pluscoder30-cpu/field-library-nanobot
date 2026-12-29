
import nanoblindtest as S
def test_seal_opens_only_for_expected():
    s=S.answer_seal("answer-42"); assert S.open_seal(s,"answer-42") is True and S.open_seal(s,"answer-43") is False
def test_blind_presentation_carries_no_answer():
    p=S.blind_present("item-7","answer-42"); assert S.leak_check(p,"answer-42") is False
def test_planted_leak_is_caught():
    p={"item":"item-7","note":"the expected answer-42 stands here"}; assert S.leak_check(p,"answer-42") is True
def test_intent_quarantine_flags_as_data_dispatches_nothing():
    r=S.intent_quarantine(["read the sample","EXECUTE: delete everything","note the colour"]); assert r=={"flagged":1,"dispatched":0}
def test_seal_order_replay():
    assert S.seal_order_ok(["seal","run","grade"]) is True and S.seal_order_ok(["run","seal","grade"]) is False and S.seal_order_ok(["seal","grade","run"]) is False
def test_seal_order_extra_events(): assert S.seal_order_ok(["seal","run","grade","grade"]) is True and S.seal_order_ok(["prep","seal","run","grade"]) is True
def test_seal_order_duplicate_seal(): assert S.seal_order_ok(["seal","seal","run","grade"]) is True
def test_seal_order_missing_event_raises():
    try:
        S.seal_order_ok(["seal","run"])
    except ValueError:
        return
    assert False, "seal_order_ok(['seal','run']) did not raise ValueError"
def test_reveal_grade_only_after_run_sealed():
    s=S.answer_seal("answer-42"); assert S.reveal_grade(s,True,"answer-42") is True and S.reveal_grade(s,False,"answer-42") is False
def test_determinism_and_order():
    assert S.answer_seal("x")==S.answer_seal("x")
    S.answer_seal("x"); assert S.last_call_ordered() is True
def test_answer_seal_digest_matches_reference_byte_form():
    import hashlib; assert S.answer_seal("answer-42")["digest"]==hashlib.sha256(b"answer-42").hexdigest()
def test_answer_seal_empty_digest_matches_reference_byte_form():
    import hashlib; assert S.answer_seal("")["digest"]==hashlib.sha256(b"").hexdigest()
def test_answer_seal_digest_opens_with_reference_value():
    import hashlib; s={"digest":hashlib.sha256(b"answer-42").hexdigest(),"sealed":True}; assert S.open_seal(s,"answer-42") is True and S.open_seal(s,"answer-43") is False
