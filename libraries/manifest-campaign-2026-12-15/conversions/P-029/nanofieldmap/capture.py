import json, nanofieldmap as S
print(json.dumps({"total":S.map_total([5618,9000,5618]),"tick":S.tick_advance(5,1),"errors":S.tick_error_count([1]*20),"half":S.half_map_stands(2,3),"stale":S.map_stale(31,30),"seal":S.map_seal([5618,9000]),"match":S.seal_matches([5618,9000],S.map_seal([5618,9000])),"stamp":S.last_call_ordered()},sort_keys=True))
