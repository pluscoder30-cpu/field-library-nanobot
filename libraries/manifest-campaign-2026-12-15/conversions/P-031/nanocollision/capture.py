import json, nanocollision as S
print(json.dumps({"overlap":S.overlap_amount(0,10,15,10),"scan":S.collision_scan([0,15,100],[10,10,5]),"count":S.collision_count([0,15,100],[10,10,5]),"contact":S.contact_record(0,10,15,10,1),"seal":S.collision_seal([5,10]),"stamp":S.last_call_ordered()},sort_keys=True))
