import json, nanocompatibility as S
print(json.dumps({"score":S.compat_score(1000,792,1),"check":S.compat_check(1000,792,792),"matrix":S.compat_matrix([1000,1000,100],500),"pairs":S.compat_pairs([1,2,3,4]),"seal":S.compat_seal([396,240]),"stamp":S.last_call_ordered()},sort_keys=True))
