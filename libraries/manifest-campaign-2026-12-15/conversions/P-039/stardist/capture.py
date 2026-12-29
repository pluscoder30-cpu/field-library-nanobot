import json, stardistfield as m
MASK = [[0,0,0,0,0],[0,1,1,1,0],[0,1,1,1,0],[0,1,1,1,0],[0,0,0,0,0]]
c = m.centroid(MASK); d = m.radial_profile(MASK, 8); v = m.polygon(c, d)
out = {"centroid": c, "dists": d, "area": m.polygon_area(v)}
print(json.dumps(out, sort_keys=True))
