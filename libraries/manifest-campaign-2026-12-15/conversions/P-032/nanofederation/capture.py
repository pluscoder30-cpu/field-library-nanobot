import json, nanofederation as S
print(json.dumps({"total":S.federation_total([1000,2000]),"seal":S.federation_seal([5618,9000]),"specific":S.federation_population_total([5617,5618,5619]),"mean":S.federation_mean([9007199254740993,9007199254740993])},sort_keys=True))
