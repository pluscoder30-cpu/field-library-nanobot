import json, nanoflux as S
print(json.dumps({"balance":S.balance_reading([10,20],[5,5]),"ground":S.balance_reading([10],[10]),"carry":S.carry_grounded([100,200]),"stage":S.register_stage(1),"stamp":S.last_call_ordered()},sort_keys=True))
