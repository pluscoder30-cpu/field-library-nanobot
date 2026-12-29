import json, nanostatisticalpower as S
G=[9000,7500,8200,7500,9100]
print(json.dumps({"k":S.k_set(2),"standing":S.file_standing(G),"budget":S.trial_budget(25),"luck_refused":S.luck_refuse({"reported":9100,"grades":G}),"stamp":S.last_call_ordered()},sort_keys=True))
