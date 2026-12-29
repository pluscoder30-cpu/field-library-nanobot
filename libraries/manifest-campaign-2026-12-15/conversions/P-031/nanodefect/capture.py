import json, nanodefect as S
print(json.dumps({"scan":S.defect_scan([1,2,3],[1,9,3]),"first":S.defect_first([9007199254740993],[9007199254740992]),"delta":S.defect_delta([9007199254740993],[1]),"cls":S.defect_class(-4),"seal":S.defect_seal([5618,9000])},sort_keys=True))
