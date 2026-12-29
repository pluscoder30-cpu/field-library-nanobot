import json, nanoconflict as S
print(json.dumps({"first":S.conflict_first([1,2,3],[1,9,3]),"dissent":S.dissent_amount(3,10),"carrier":S.carrier_conflict(5,6),"seal":S.conflict_seal([5,10]),"pair":S.conflict_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
