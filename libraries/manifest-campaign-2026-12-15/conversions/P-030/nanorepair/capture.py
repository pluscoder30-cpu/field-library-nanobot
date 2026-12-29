import json, nanorepair as S
print(json.dumps({"scan":S.repair_scan([1,2,3],[1,9,3]),"delta":S.heal_delta(5000,9500),"target":S.target_passes(9500),"census":S.census_balanced(12,12),"seal":S.repair_plan([5618,9000])},sort_keys=True))
