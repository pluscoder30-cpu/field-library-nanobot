import json, nanodiscovery as S
print(json.dumps({"total":S.discovery_total([5,10]),"mean":S.discovery_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"flags":S.flag_count([0,50,100,150],100),"control":S.control_passes(0,100,50),"seal":S.discovery_seal([5,10]),"pair":S.discovery_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
