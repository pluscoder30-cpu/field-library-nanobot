import json, nanoconsciousnessmap as S
print(json.dumps({"total":S.map_total([1,2],[10],[100]),"count":S.map_count([1,2],[10],[100]),"seal":S.map_seal([1,2],[3],[4]),"single":S.map_single_seal([5,10]),"stamp":S.last_call_ordered()},sort_keys=True))
