import json, nanoprovenance as S
print(json.dumps({"origin":S.origin_count([1,1]),"pin":S.pin_total([100,200]),"match":S.match_count([1,2],[1,9]),"gated":S.count_gated([5618,10]),"stamp":S.last_call_ordered()},sort_keys=True))
