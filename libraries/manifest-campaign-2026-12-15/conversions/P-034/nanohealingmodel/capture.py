import json, nanohealingmodel as S
print(json.dumps({"total":S.healing_total([5,10]),"mean":S.healing_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"interval":S.delta_count([0,50,100,150],0,100),"update":S.update_total([5,10],7),"div":S.healing_floor_div(-7,2),"seal":S.healing_seal([5,10]),"pair":S.healing_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
