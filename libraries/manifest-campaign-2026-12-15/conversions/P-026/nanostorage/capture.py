import json, nanostorage as S
print(json.dumps({"landed":S.landed_count([1,1,1]),"payload":S.total_payload([100,200,300]),"resolve":S.resolve_first([11,42,22],42),"standing":S.count_standing([4000,5618,9000]),"digest":S.payload_digest("abc"),"stamp":S.last_call_ordered()},sort_keys=True))
