import json, nanoplacement as S
print(json.dumps({"cand":S.place_candidate([1000,2000]),"drive":S.place_drive(-45,10),"off":S.place_offset(9007199254740992,9007199254740993),"seal":S.place_seal([5618,9000])},sort_keys=True))
