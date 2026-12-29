import json, nanomembrane as S
print(json.dumps({"flux":S.transport_flux(750000,2000000),"state":S.gate_state(600000),"delta":S.integrity_delta(500000,700000),"mean":S.thickness_mean_floor([10,20,25]),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
