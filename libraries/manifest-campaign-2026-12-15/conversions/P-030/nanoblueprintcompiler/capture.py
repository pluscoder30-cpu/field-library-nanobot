import json, nanoblueprintcompiler as S
print(json.dumps({"program":S.compile([1,1,1,0,7,9,9,3]),"count":S.program_count([1,1,1,0]),"quorum":S.quorum_gate([5618,9000]),"owed":S.dose_owed(100,60)},sort_keys=True))
