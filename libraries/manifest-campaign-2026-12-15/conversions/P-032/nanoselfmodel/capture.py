import json, nanoselfmodel as S
print(json.dumps({"has":S.has_capability([1,2,3],2),"count":S.capability_count([2,2,3],2),"total":S.capability_total([1,2,3]),"seal":S.selfmodel_seal([5,10]),"pair":S.selfmodel_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
