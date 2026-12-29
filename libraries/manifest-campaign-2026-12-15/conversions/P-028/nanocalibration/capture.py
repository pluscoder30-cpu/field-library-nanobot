import json, nanocalibration as S
print(json.dumps({"total":S.drift_total([1,2,3]),"count":S.baseline_count([1,1,1]),"gated":S.count_gated([4000,5618,9000]),"stamp":S.last_call_ordered(),"gap":S.recal_gap([10,20],[5,5]),"balanced":S.drift_zero([3,-1,-2]),"seal":S.record_seal(b'phi-packet')},sort_keys=True))
