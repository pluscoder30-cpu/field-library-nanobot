import json, nanomemory as S
print(json.dumps({"total":S.memory_total([1000,2000]),"seal":S.memory_seal([5618,9000]),"specific":S.memory_rest_total([5617,5618,5619]),"mean":S.memory_mean([9007199254740993,9007199254740993])},sort_keys=True))
