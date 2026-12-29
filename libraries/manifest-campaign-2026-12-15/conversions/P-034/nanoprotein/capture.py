import json, nanoprotein as S
print(json.dumps({"total":S.conformation_total([5,10]),"delta":S.conformation_delta([5,10],[3,12]),"mean":S.segment_mean_floor([10,20,25]),"protein":S.resolve_protein(425),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
