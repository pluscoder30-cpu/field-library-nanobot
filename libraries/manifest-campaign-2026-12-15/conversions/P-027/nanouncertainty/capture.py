import json, nanouncertainty as S
print(json.dumps({"readings":S.reading_count([1,1]),"bound":S.bound_total([1,10]),"spread":S.closure_spread([10,25]),"gated":S.count_gated([7000,100]),"stamp":S.last_call_ordered()},sort_keys=True))
