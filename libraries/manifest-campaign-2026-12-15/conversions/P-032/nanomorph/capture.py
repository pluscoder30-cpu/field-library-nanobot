import json, nanomorph as S
print(json.dumps({"total":S.morph_total([1000,2000]),"seal":S.morph_seal([5618,9000]),"specific":S.morph_formation_total([5617,5618,5619]),"mean":S.morph_mean([9007199254740993,9007199254740993])},sort_keys=True))
