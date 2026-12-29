import json, warpfield as wf
out={"saxpy":wf.saxpy(2.0,[1.,2.,3.],[10.,10.,10.]),"dot":wf.dot([1.,2.,3.],[4.,5.,6.]),"norm":round(wf.norm([3.,4.]),10)}
print(json.dumps(out,sort_keys=True))
