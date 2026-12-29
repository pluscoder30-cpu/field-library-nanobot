import json, nanosurrogate as S
print(json.dumps({"total":S.surrogate_total([5,10]),"mean":S.surrogate_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"range":S.surrogate_range([5,10,-3]),"promote":S.promote_needed(6000,5000),"seal":S.surrogate_seal([5,10]),"pair":S.surrogate_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
