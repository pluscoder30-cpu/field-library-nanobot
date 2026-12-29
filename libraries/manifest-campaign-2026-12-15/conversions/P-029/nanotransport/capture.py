import json, nanotransport as S
print(json.dumps({"total":S.transport_total([5618,9000]),"fidelity_milli":S.fidelity_milli(3,2),"carried":S.transport_coherence(9000,3,2),"stands":S.arrival_stands(5618),"diffuse":S.diffuse_total([10,20],3),"stamp":S.last_call_ordered()},sort_keys=True))
