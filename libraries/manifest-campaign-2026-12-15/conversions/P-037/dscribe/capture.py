
import json, dscribefield as m
pos=[(0.0,0.0,0.0),(1.4,0.2,0.0),(0.3,1.1,0.5)]; z=[6.0,1.0,8.0]; ms=[12.0,1.0,16.0]
out={"com": m.centre_of_mass(pos, ms), "dist": m.pairwise_distances(pos),
     "desc": m.descriptor_vector(pos, z), "soap": m.soap_like(pos, z),
     "coulomb0": m.coulomb_matrix(pos, z)[0]}
print(json.dumps(out, sort_keys=True))
