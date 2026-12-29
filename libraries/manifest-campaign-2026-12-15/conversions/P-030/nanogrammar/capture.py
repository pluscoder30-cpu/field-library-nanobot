import json, nanogrammar as S
print(json.dumps({"parsed":S.parse("3-1-4"),"text":S.express([3,1,4]),"grown":S.transform([1,2,3],1),"dialect":S.dialect_id("growth"),"scale":S.scale_milli(4),"total":S.arrangement_total([3,1,4]),"seal":S.grammar_seal([3,1,4]),"match":S.seal_matches([3,1,4],S.grammar_seal([3,1,4])),"stamp":S.last_call_ordered()},sort_keys=True))
