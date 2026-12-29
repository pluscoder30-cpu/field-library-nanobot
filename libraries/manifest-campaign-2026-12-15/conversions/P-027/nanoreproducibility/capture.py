import json, nanoreproducibility as S
print(json.dumps({"count":S.recreate_count([1,1]),"param":S.param_total([10,20]),"div_first":S.divergence_first([1,2,3],[1,9,3]),"identical":S.identical_flag([1,2],[1,2]),"stamp":S.last_call_ordered()},sort_keys=True))
