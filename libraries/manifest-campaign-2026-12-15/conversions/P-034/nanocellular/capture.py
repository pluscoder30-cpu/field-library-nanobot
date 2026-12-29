import json, nanocellular as S
print(json.dumps({"voxels":S.voxel_total([3,4,5]),"boundary":S.boundary_count([3,4,5]),"cap":S.cap_check(5740566),"agents":S.agent_total([100,176]),"mean":S.agent_mean_floor([10,20,25]),"seal":S.record_seal([5,10]),"pair":S.pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
