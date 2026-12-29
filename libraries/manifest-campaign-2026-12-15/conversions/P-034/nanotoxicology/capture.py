import json, nanotoxicology as S
print(json.dumps({"total":S.exposure_total([5,10]),"mean":S.exposure_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"interval":S.threshold_count([0,50,100,150],0,100),"update":S.update_total([5,10],7),"div":S.exposure_floor_div(-7,2),"seal":S.exposure_seal([5,10]),"pair":S.exposure_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
