
import nanoevidence as S
def test_claim_with_road_files():
    r=S.claim_file("gate holds at 0.5618","field_layer.weave -> seat grade"); assert r["filed"] is True
def test_roadless_claim_refused():
    r=S.claim_file("gate holds",""); assert r["filed"] is False
def test_walk_recomputes_bound_hash():
    b=S.evidence_bind(b"receipt-body-1"); rec={"receipt":b"receipt-body-1","bound":b}; assert S.claim_walk(rec) is True
def test_walk_fails_on_mismatched_receipt():
    b=S.evidence_bind(b"receipt-body-1"); rec={"receipt":b"receipt-body-2","bound":b}; assert S.claim_walk(rec) is False
def test_declared_presented_as_measured_refused():
    r=S.filing_label("MEASURED","DECLARED"); assert r["refused"] is True and r["label"]=="DECLARED"
def test_label_at_own_strength_stands():
    r=S.filing_label("RECORDED","RECORDED"); assert r["refused"] is False and S.label_rank("MEASURED")==4 and S.label_rank("DECLARED")==1
def test_determinism_and_order():
    assert S.evidence_bind(b"x")==S.evidence_bind(b"x")
    S.claim_file("c","r"); assert S.last_call_ordered() is True
def test_evidence_bind_digest_matches_reference_byte_form():
    import hashlib; assert S.evidence_bind(b"receipt-body-1")==hashlib.sha256(b"receipt-body-1").hexdigest()
def test_evidence_bind_single_byte_digest_matches_reference_byte_form():
    import hashlib; assert S.evidence_bind(b"x")==hashlib.sha256(b"x").hexdigest()
def test_claim_walk_accepts_reference_bound_value():
    import hashlib; rec={"receipt":b"receipt-body-1","bound":hashlib.sha256(b"receipt-body-1").hexdigest()}; assert S.claim_walk(rec) is True
