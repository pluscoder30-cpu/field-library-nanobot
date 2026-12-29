import json, nanoconsensus as S
print(json.dumps({"total":S.consensus_total([1000,2000]),"seal":S.consensus_seal([5618,9000]),"specific":S.consensus_agreeing([5617,5618,5619]),"mean":S.consensus_mean([9007199254740993,9007199254740993])},sort_keys=True))
