import json, nanocombinatorics as S
print(json.dumps({"total":S.nanocombinatorics_total([1000,2000]),"seal":S.nanocombinatorics_seal([5618,9000]),"specific":S.count_gated([5617,5618,5619]),"mean":S.nanocombinatorics_mean([9007199254740993,9007199254740993])},sort_keys=True))
