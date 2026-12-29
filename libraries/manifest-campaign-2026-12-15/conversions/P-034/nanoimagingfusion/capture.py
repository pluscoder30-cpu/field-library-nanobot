import json, nanoimagingfusion as S
print(json.dumps({"total":S.fusion_total([5,10]),"mean":S.fusion_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"interval":S.freshness_count([0,50,100,150],0,100),"update":S.update_total([5,10],7),"div":S.fusion_floor_div(-7,2),"seal":S.fusion_seal([5,10]),"pair":S.fusion_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
