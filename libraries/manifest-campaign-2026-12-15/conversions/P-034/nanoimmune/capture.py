import json, nanoimmune as S
print(json.dumps({"total":S.immune_total([5,10]),"mean":S.immune_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"interval":S.acceptance_count([0,50,100,150],0,100),"update":S.update_total([5,10],7),"div":S.immune_floor_div(-7,2),"seal":S.immune_seal([5,10]),"pair":S.immune_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
