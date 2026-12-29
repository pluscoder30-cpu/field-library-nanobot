import json, nanodriver as S
print(json.dumps({"readings":S.reading_count([1,1,1]),"range":S.total_range_tenths([27,30,15]),"within":S.count_within([10,27,45,30],30),"calibrated":S.count_calibrated([2,1,2,2],2),"present":S.instrument_present(7,7),"stamp":S.last_call_ordered()},sort_keys=True))
