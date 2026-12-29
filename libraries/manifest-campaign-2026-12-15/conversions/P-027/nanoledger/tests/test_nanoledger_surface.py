
import nanoledger as S
def _chain(n=3):
    c=[]
    for i in range(n):
        r=S.seal(c,{"model":"phi-bed-1","body":f"reading-{i}"}); assert r["sealed"] is True; c=r["chain"]
    return c
def test_genesis_exact():
    import hashlib; assert S.GENESIS==hashlib.sha256(b"PHIBED-GENESIS-phi-bed-1").hexdigest()
def test_full_walk_clean():
    v=S.verify_chain(_chain()); assert v=={"gaps":0,"broken":0,"genesis_ok":True}
def test_seal_refuses_no_model_block():
    assert S.seal([],{"body":"x"})["sealed"] is False
def test_tamper_body_fails():
    c=_chain(); c[1]["report"]={"model":"phi-bed-1","body":"forged"}
    v=S.verify_chain(c); assert v["broken"]>0 and S.quarantine_latch(v) is True
def test_tamper_removal_gaps():
    c=_chain(); del c[1]; v=S.verify_chain(c); assert v["gaps"]>0 or v["broken"]>0
def test_anchor_bind_extends_chain():
    r=S.anchor_bind(_chain(1),"session-state"); assert r["sealed"] is True and S.verify_chain(r["chain"])["broken"]==0
def test_predecessor_kept_beside():
    assert S.predecessor_keep("chain.pre-link-repair","chain")==["chain.pre-link-repair","chain"]
def test_determinism_and_order():
    assert S.verify_chain(_chain())==S.verify_chain(_chain())
    S.seal([],{"model":"m","body":"b"}); assert S.last_call_ordered() is True
def test_seal_body_hash_matches_reference_byte_form():
    import hashlib; r=S.seal([],{"model":"m","body":"b"}); assert r["entry"]["body_hash"]==hashlib.sha256(b"b").hexdigest()
def test_seal_entry_hash_matches_reference_byte_form():
    import hashlib; r=S.seal([],{"model":"m","body":"b"}); body=hashlib.sha256(b"b").hexdigest(); assert r["entry"]["hash"]==hashlib.sha256((S.GENESIS+body).encode()).hexdigest()
def test_chain_hashes_match_reference_byte_form():
    import hashlib; c=_chain(); assert c[0]["body_hash"]==hashlib.sha256(b"reading-0").hexdigest() and c[0]["hash"]==hashlib.sha256((S.GENESIS+c[0]["body_hash"]).encode()).hexdigest()
