import json, nanoentropy as S
print(json.dumps({"total":S.entropy_total([5618,9000]),"dispersal":S.dispersal_total([6000,7000,9000]),"rate":S.dispersal_rate([100,300],2),"seal":S.entropy_seal([5618,9000]),"match":S.seal_matches([5618,9000],S.entropy_seal([5618,9000])),"stamp":S.last_call_ordered()},sort_keys=True))
