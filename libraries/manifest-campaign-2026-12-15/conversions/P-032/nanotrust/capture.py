import json, nanotrust as S
print(json.dumps({"total":S.trust_total([5,10]),"mean":S.trust_mean_floor([10,20,25]),"gate":S.two_sided_gate(6000,50,100),"decayed":S.decayed_trust(1000,31,30),"seal":S.trust_seal([5,10]),"pair":S.trust_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
