import json, nanodistributed as S
print(json.dumps({"commissions":S.commission_count([1,1,1]),"yield":S.total_yield([40,60,25]),"returned":S.count_returned([2,1,2],2),"ancestry":S.ancestry_whole([5,7,9],[5,7,9]),"per":S.yield_per_commission(1000,10),"stamp":S.last_call_ordered()},sort_keys=True))
