import json
import mdtrajfield as md
XYZ = [[[0.0, 0.0, 0.0], [3.0, 0.0, 0.0], [3.0, 4.0, 0.0]],
       [[0.0, 0.0, 0.0], [3.0, 0.0, 0.0], [3.0, 4.0, 1.0]]]
t = md.Trajectory(XYZ, 3)
out = {"d": [[round(v, 9) for v in row] for row in md.compute_distances(t, [(0, 1), (0, 2)])],
       "rmsd": [round(v, 9) for v in md.rmsd(t)],
       "rg": [round(v, 9) for v in md.compute_rg(t)]}
print(json.dumps(out, sort_keys=True))
