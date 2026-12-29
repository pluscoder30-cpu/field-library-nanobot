import json, nanofractal as S
print(json.dumps({"total":S.pattern_total([5618,9000]),"term":S.ladder_term(10),"recursion":S.recursion_holds(8),"similar":S.self_similar([1,2],[1,2]),"seal":S.fractal_seal([5618,9000]),"match":S.seal_matches([5618,9000],S.fractal_seal([5618,9000])),"stamp":S.last_call_ordered()},sort_keys=True))
