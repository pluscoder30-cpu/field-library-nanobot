import json, nanosecurity as S
print(json.dumps({"receipts":S.receipt_count([1,1,1]),"bytes":S.total_sealed_bytes([100,200,50]),"breaks":S.chain_breaks([11,22,33],[11,22,33]),"intact":S.chain_intact([11,22,33],[11,22,33]),"genesis":S.genesis_ok(4242,4242),"digest":S.seal_digest("abc"),"stamp":S.last_call_ordered()},sort_keys=True))
