import json, nanoledger as S
c=[]
for i in range(3):
    c=S.seal(c,{"model":"phi-bed-1","body":f"reading-{i}"})["chain"]
t=[dict(e) for e in c]; t[1]["report"]={"model":"phi-bed-1","body":"forged"}
print(json.dumps({"verify":S.verify_chain(c),"tamper_broken":S.verify_chain(t)["broken"],"latch":S.quarantine_latch(S.verify_chain(t)),"genesis":S.GENESIS[:16],"stamp":S.last_call_ordered()},sort_keys=True))
