
import json, prodyfield as m
A = [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)]
B = [(x+1.0, y, z) for x, y, z in A]
out = {"centroid": m.centroid(A), "rmsd": m.rmsd(A, B), "rmsd_aligned": m.rmsd_aligned(A, B),
       "rg": m.radius_of_gyration(A), "dm_row1": m.distance_matrix(A)[1]}
print(json.dumps(out, sort_keys=True))
