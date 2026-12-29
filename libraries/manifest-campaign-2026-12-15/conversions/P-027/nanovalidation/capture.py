import json, nanovalidation as S
print(json.dumps({"plan":S.plan_count([1,1]),"delta":S.delta_total([100],[150]),"owed":S.census_owed(10,7),"balanced":S.census_balanced(10,7,3),"stamp":S.last_call_ordered()},sort_keys=True))
