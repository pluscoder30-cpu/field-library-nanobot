import json, nanothermal as S
print(json.dumps({"total":S.standing_total([1,2,3]),"count":S.window_count([1,1,1]),"gated":S.count_in_band([4000,5618,9000]),"stamp":S.last_call_ordered(),"gap":S.couple_gap([10,20],[5,5]),"balanced":S.drift_balanced([3,-1,-2])},sort_keys=True))
