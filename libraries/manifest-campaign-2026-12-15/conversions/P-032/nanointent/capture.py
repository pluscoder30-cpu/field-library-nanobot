import json, nanointent as S
print(json.dumps({"total":S.intent_total([1000,2000]),"seal":S.intent_seal([5618,9000]),"specific":S.intent_plan_total([5617,5618,5619]),"mean":S.intent_mean([9007199254740993,9007199254740993])},sort_keys=True))
