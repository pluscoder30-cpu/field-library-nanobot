import json, nanosymmetry as S
print(json.dumps({"angle":S.angle_milli(3),"unit":S.unit_size([1,2,1,2]),"present":S.symmetry_present([1,2,1,2]),"repeats":S.repeat_count([1,2,1,2]),"brk":S.break_index([1,2,1,9],2),"seal":S.symmetry_seal([1,2,1,2]),"match":S.seal_matches([1,2,1,2],S.symmetry_seal([1,2,1,2])),"stamp":S.last_call_ordered()},sort_keys=True))
