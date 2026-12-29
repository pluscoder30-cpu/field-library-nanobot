import json, nanoinvariant as S
print(json.dumps({"props":S.invariant_props([3,1,4]),"check":S.invariant_check([3,1,4],[4,1,3]),"broken":S.broken_invariant([1,2],[1,2,0]),"ladder":S.ladder_invariant_at(9),"seal":S.invariant_seal([3,1,4]),"match":S.seal_matches([3,1,4],S.invariant_seal([3,1,4])),"stamp":S.last_call_ordered()},sort_keys=True))
