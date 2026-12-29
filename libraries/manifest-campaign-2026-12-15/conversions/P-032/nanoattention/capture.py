import json, nanoattention as S
print(json.dumps({"total":S.attention_total([1000,2000]),"seal":S.attention_seal([5618,9000]),"specific":S.attention_first_below([5617,5618,5619]),"mean":S.attention_mean([9007199254740993,9007199254740993])},sort_keys=True))
