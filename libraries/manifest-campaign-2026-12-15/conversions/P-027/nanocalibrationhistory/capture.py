import json, nanocalibrationhistory as S
print(json.dumps({"register":S.register_count([1,1]),"manifest":S.manifest_total([8,8]),"match":S.manifest_match([1,2],[1,2]),"walk":S.walk_total([100]),"stamp":S.last_call_ordered()},sort_keys=True))
