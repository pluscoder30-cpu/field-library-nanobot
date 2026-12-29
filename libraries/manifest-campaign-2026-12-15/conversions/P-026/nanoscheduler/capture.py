import json, nanoscheduler as S
print(json.dumps({"entries":S.entry_count([1,1,1]),"interval":S.total_interval([60,120,30]),"next":S.next_interval([60,120,30]),"due":S.count_due([100,200,300],200),"never_fired":S.never_fired_count([0,2,0,1],0),"stamp":S.last_call_ordered()},sort_keys=True))
