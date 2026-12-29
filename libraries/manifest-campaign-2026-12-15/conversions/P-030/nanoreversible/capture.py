import json, nanoreversible as S
print(json.dumps({"cost":S.reversal_cost(9000),"invariant":S.invariant_millihz(4),"ground":S.ground_reading(),"restore":S.restore([10,20],[10,20]),"seal":S.snapshot([5618,9000])},sort_keys=True))
