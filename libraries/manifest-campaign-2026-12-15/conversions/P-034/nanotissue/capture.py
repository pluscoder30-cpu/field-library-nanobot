import json, nanotissue as S
print(json.dumps({"family":S.material_family(2),"edge":S.longest_edge([100,59431,200]),"scale":S.scale_micro(59431),"volume":S.volume_total([264,824]),"gate":S.within_volume_gate(2131,1000000),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
