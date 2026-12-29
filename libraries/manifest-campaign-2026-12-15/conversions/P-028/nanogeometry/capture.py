import json, nanogeometry as S
print(json.dumps({"total":S.slot_total([1,2,3]),"count":S.lattice_count([1,1,1]),"gated":S.count_gated([4000,5618,9000]),"stamp":S.last_call_ordered(),"gap":S.relate_gap([10,20],[5,5]),"balanced":S.volume_balanced([3,-1,-2])},sort_keys=True))
