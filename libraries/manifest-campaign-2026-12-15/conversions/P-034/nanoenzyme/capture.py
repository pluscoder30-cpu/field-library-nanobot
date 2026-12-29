import json, nanoenzyme as S
print(json.dumps({"total":S.rate_total([5,10]),"mean":S.rate_mean_floor([10,20,25]),"coast":S.coast_check(100,200),"species":S.species_total([8374]),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
