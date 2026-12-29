import json, openmmfield as of
pos=[0.,0.,0., 2.,0.,0., 0.,3.,0.]
out={"bond_e":of.bond_energy(2.0),"nb_e":round(of.nonbonded_energy(1.5),10),"total":round(of.total_energy(pos,[(0,1)]),10)}
print(json.dumps(out,sort_keys=True))
