import json, nanosensorfusion as S
print(json.dumps({"total":S.fuse_total([1,2,3]),"count":S.provenance_count([1,1,1]),"gated":S.count_gated([4000,5618,9000]),"stamp":S.last_call_ordered(),"joint":S.joint_total([1,2],[3,4])},sort_keys=True))
