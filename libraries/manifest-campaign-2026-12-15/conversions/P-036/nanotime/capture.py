
import json, nanotime as S
print(json.dumps({"total":S.total([5,10]),"mean":S.mean_floor([10,20,25]),"gate":S.gate_passes(600000),"max":S.max_value([5,10,-3]),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"fresh":S.fresh_within(30,30),"share":S.time_share(100,3),"stamp":S.last_call_ordered()},sort_keys=True))
