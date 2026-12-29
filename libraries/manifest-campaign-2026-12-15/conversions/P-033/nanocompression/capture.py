import json, nanocompression as S
print(json.dumps({"total":S.pack_total([5,10]),"mean":S.pack_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"ratio":S.compression_ratio(1000,10),"preserved":S.preserved_count(100,3),"seal":S.pack_seal([5,10]),"pair":S.pack_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
