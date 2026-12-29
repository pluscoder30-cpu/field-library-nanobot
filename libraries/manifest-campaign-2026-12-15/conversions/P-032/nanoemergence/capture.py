import json, nanoemergence as S
print(json.dumps({"first":S.deviation_first([1,2,3],[1,9,3]),"count":S.deviation_count([1,2,3],[1,9,8]),"crossing":S.crossing_cycle([100,5618]),"seal":S.emergence_seal([5,10]),"pair":S.emergence_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
