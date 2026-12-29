import json, lammpsfield as lf
pos=[0.,0.,0., 1.5,0.,0., 0.,1.5,0.]
out={"e":round(lf.total_energy(pos),10),"f":[round(x,10) for x in lf.compute_forces(pos)],"ke":round(lf.kinetic_energy([0.1,0.,0., 0.,0.2,0., 0.,0.,0.3],[1.0,1.0,1.0]),10)}
print(json.dumps(out,sort_keys=True))
