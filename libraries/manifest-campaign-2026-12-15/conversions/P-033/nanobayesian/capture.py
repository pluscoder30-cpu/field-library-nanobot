import json, nanobayesian as S
print(json.dumps({"total":S.belief_total([5,10]),"mean":S.belief_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"credible":S.credible_count([0,50,100,150],0,100),"update":S.update_total([5,10],7),"seal":S.belief_seal([5,10]),"pair":S.belief_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
