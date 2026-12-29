import json, nanoreputation as S
print(json.dumps({"total":S.reputation_total([5,10]),"best":S.best_score([3,9,4]),"adopted":S.adopted_count([5617,5618]),"seal":S.reputation_seal([5,10]),"pair":S.reputation_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
