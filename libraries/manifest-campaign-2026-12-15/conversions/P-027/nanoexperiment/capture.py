import json, nanoexperiment as S
print(json.dumps({"declared":S.declare_count([1,1,1]),"carriers":S.carrier_total([1,2,3]),"gated":S.count_gated([4000,5618,9000]),"gap":S.paired_gap([10,20],[5,5]),"balanced":S.reckon_balanced([3,-1,-2]),"stamp":S.last_call_ordered()},sort_keys=True))
