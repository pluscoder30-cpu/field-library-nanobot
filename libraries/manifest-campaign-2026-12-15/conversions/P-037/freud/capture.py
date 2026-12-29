
import json, freudfield as m
pos=[(0.0,0.0,0.0),(1.0,0.0,0.0),(0.0,1.5,0.0),(2.0,2.0,0.0)]
out={"rdf": m.rdf(pos, rmax=3.0, bins=6), "neigh": m.neighbor_count(pos, 1.6),
     "msd": m.msd(pos, [(x+0.1,y,z) for (x,y,z) in pos]), "mean_d": m.mean_distance(pos)}
print(json.dumps(out, sort_keys=True))
