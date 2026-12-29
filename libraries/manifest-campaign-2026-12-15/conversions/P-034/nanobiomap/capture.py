import json, nanobiomap as S
print(json.dumps({"total":S.anchor_total([5,10]),"mean":S.anchor_mean_floor([10,20,25]),"gate":S.gate_passes(600000),"max":S.anchor_max([5,10,-3]),"rung":S.rung_of(950000),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
