import json, nanoblueprint as S
print(json.dumps({"total":S.plan_total([5618,9000]),"gaps":S.blueprint_check([1,9,2],[1,2]),"ready":S.blueprint_ready([1,2],[1,2]),"seal":S.blueprint_draft([5618,9000])},sort_keys=True))
