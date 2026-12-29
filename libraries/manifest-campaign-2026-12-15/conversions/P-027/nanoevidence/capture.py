import json, nanoevidence as S
b=S.evidence_bind(b"receipt-body-1")
print(json.dumps({"filed":S.claim_file("gate holds","road-1"),"refused":S.claim_file("gate holds",""),"walk":S.claim_walk({"receipt":b"receipt-body-1","bound":b}),"upgrade":S.filing_label("MEASURED","DECLARED"),"stamp":S.last_call_ordered()},sort_keys=True))
