import json, nanocomplexity as S
print(json.dumps({"total":S.cost_total([5,10]),"mean":S.cost_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"max":S.cost_max([5,10,-3]),"per_unit":S.cost_per_unit(100,3),"seal":S.cost_seal([5,10]),"pair":S.cost_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
