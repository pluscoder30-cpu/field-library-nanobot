import json, nanomultiscale as S
print(json.dumps({"total":S.spine_total([5618,9000,5618]),"lift":S.lift_total([1,2,3],2),"lower":S.lower_total([10000],1),"equal":S.spine_equal([1,2],[1,2]),"seal":S.spine_seal([5618,9000]),"match":S.seal_matches([5618,9000],S.spine_seal([5618,9000])),"stamp":S.last_call_ordered()},sort_keys=True))
