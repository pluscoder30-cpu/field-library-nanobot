import json, nanotelemetry as S
print(json.dumps({"count":S.reading_count([9000,8000]),"total":S.total_readings([100,200]),"over":S.over_gate([9000,3000,7000]),"kinds":S.kinds_unblended(["MEASURED","CALCULATED"]),"mean":S.mean_floor([10,20,30])},sort_keys=True))
