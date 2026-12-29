import json, nanoswarm as S
print(json.dumps({"total":S.swarm_total([1000,2000]),"seal":S.swarm_seal([5618,9000]),"specific":S.swarm_census([5617,5618,5619]),"mean":S.swarm_mean([9007199254740993,9007199254740993])},sort_keys=True))
