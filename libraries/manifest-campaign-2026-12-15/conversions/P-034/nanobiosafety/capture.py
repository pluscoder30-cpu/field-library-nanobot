import json, nanobiosafety as S
print(json.dumps({"total":S.safety_total([5,10]),"mean":S.safety_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"interval":S.limit_count([0,50,100,150],0,100),"update":S.update_total([5,10],7),"div":S.safety_floor_div(-7,2),"seal":S.safety_seal([5,10]),"pair":S.safety_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
