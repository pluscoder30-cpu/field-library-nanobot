import json, genesisfield as gf
e={"positions":[0.,0.,0., 2.,0.,0.],"velocities":[0.,0.,0., 1.,0.,0.],"masses":[1.0,2.0],"bonds":[(0,1)]}
out=gf.scene_step([e],0.01)
o={"spring_e":gf.spring_energy(2.0),"ke":round(gf.kinetic_energy(e["velocities"],e["masses"]),10),"total":round(gf.total_energy(e["positions"],e["velocities"],e["masses"],e["bonds"]),10),"scene_e":round(gf.scene_energy([e]),10),"p":[round(x,10) for x in out[0]["positions"]],"v":[round(x,10) for x in out[0]["velocities"]]}
print(json.dumps(o,sort_keys=True))
