import json, vedofield as vf
TET=[0.,0.,0., 1.,0.,0., 0.,1.,0., 0.,0.,1.]; FACES=[0,2,1, 0,1,3, 0,3,2, 1,2,3]
out={"centroid":[round(x,10) for x in vf.centroid(TET)],"bbox":vf.bounding_box(TET),"area":round(vf.surface_area(TET,FACES),10),"volume":round(vf.signed_volume(TET,FACES),10)}
print(json.dumps(out,sort_keys=True))
