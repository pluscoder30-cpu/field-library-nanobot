import json, nanomesh as S
print(json.dumps({"total":S.mesh_total([1000,2000]),"seal":S.mesh_seal([5618,9000]),"specific":S.mesh_single_hop([5617,5618,5619]),"mean":S.mesh_mean([9007199254740993,9007199254740993])},sort_keys=True))
