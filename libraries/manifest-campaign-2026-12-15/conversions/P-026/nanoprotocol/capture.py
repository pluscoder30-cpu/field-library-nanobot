import json, nanoprotocol as S
print(json.dumps({"packets":S.packet_count([1,1,1]),"bytes":S.total_payload_bytes([100,250]),"ancestry":S.max_ancestry_depth([2,5,3]),"pin":S.pin_ok(4211,4211),"digest":S.pin_digest("abc"),"stamp":S.last_call_ordered()},sort_keys=True))
