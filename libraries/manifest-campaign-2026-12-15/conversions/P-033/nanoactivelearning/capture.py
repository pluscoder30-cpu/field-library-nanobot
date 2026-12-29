import json, nanoactivelearning as S
print(json.dumps({"total":S.learning_total([5,10]),"mean":S.learning_mean_floor([10,20,25]),"gate":S.gate_passes(6000),"gap":S.gap_score(30,100),"select":S.select_experiment([10,70,40]),"seal":S.learning_seal([5,10]),"pair":S.learning_pair_seal([1,2],[3]),"stamp":S.last_call_ordered()},sort_keys=True))
