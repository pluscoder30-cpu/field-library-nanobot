import json, nanoresourcemanager as S
print(json.dumps({"roster":S.roster_count([1,1,1]),"issued":S.total_issued([10,20,30]),"owed":S.roster_owed(60,55),"home":S.all_home(60,60),"promoted":S.count_promoted([1,2,3,1],1),"stamp":S.last_call_ordered()},sort_keys=True))
