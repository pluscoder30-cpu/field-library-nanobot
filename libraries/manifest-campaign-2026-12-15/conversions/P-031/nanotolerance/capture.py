import json, nanotolerance as S
print(json.dumps({"check":S.tolerance_check(105,100,10),"dev":S.tolerance_deviation(95,100),"margin":S.tolerance_margin(105,100,10),"carry":S.tolerance_carry(2700,2700),"many":S.check_many([100,120],100,10),"seal":S.tolerance_seal([10,100]),"stamp":S.last_call_ordered()},sort_keys=True))
