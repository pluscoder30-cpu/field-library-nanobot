import json, nanobiomarker as S
print(json.dumps({"delta":S.indicator_delta(249885,950000),"agree":S.agreement_count([1,2,3],[1,9,3]),"total":S.read_total([5,10]),"mean":S.read_mean_floor([10,20,25]),"code":S.register_lookup(1001),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
