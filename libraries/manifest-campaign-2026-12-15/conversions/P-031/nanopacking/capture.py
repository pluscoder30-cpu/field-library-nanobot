import json, nanopacking as S
print(json.dumps({"propose":S.packing_propose([1000,2000]),"score":S.packing_score(1,3),"fit":S.packing_fit(1,9007199254740993),"seal":S.packing_seal([5618,9000])},sort_keys=True))
