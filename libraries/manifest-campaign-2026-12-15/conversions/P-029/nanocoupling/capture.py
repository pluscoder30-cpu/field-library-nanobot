import json, nanocoupling as S
print(json.dumps({"total":S.coupling_total([5618,9000]),"coupled":S.couple_total([1000,2000],[500,500],7922),"kappa":S.kappa_of(5),"gated":S.count_gated([5617,5618]),"decoupled":S.decouple_value(2000,1000,5000),"stamp":S.last_call_ordered()},sort_keys=True))
