import json, simpleitkfield as sf
IMG=[0.,10.,20.,30., 40.,50.,60.,70., 80.,90.,100.,110.]
m=sf.threshold(IMG,50)
out={"mean":sf.mean_intensity(IMG),"mask":m,"dice":sf.dice(m,sf.threshold(IMG,60)),"centroid":sf.mask_centroid([0.,0.,0.,0., 0.,1.,1.,0., 0.,1.,1.,0., 0.,0.,0.,0.],4,4)}
print(json.dumps(out,sort_keys=True))
