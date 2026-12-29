import json, nanomaterialdb as S
print(json.dumps({"total":S.material_total([1000,792,721]),"mean":S.material_mean([10,20,25]),"get":S.material_get([1000,792,721],1),"put":S.material_put([1,2],3,1),"seal":S.material_seal([1000,792]),"stamp":S.last_call_ordered()},sort_keys=True))
