import json, nanorecovery as S
print(json.dumps({"restore":S.restore_value(4242),"census":S.census_balanced(10,6,4),"recall":S.recall_balanced(12,12),"repair":S.repair_verified(0),"missed":S.missed_entered(1),"floor":S.stop_floor()},sort_keys=True))
