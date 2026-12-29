import json, nanoscenario as S
print(json.dumps({"total":S.total([5,10]),"mean":S.mean_floor([10,20,25]),"gate":S.gate_passes(600000),"max":S.max_value([5,10,-3]),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"err":S.landing_error(105,100),"bar":S.landing_within_bar(1005,1000),"stamp":S.last_call_ordered()},sort_keys=True))
