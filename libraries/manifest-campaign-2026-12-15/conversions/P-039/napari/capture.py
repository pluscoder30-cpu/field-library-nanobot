import json, naparifield as nf
IMG=[0.,1.,2.,3., 4.,5.,6.,7.]
out={"mean":nf.mean_intensity(IMG),"contrast":nf.contrast(IMG),"maxp":nf.max_projection(IMG,2,4),"meanp":nf.mean_projection(IMG,2,4),"blend":nf.blend(IMG,IMG[::-1],0.25)}
print(json.dumps(out,sort_keys=True))
