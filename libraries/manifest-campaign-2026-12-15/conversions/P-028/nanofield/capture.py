import json, nanofield as S
print(json.dumps({"total":S.field_total([1,2,3]),"count":S.anchor_count([1,1,1]),"gated":S.count_gated([4000,5618,9000]),"stamp":S.last_call_ordered(),"gap":S.field_delta([10,20],[5,5]),"balanced":S.delta_zero([1,2],[3])},sort_keys=True))
