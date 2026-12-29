
import json, hoomdfield as m
pos=[(0.0,0.0,0.0),(1.2,0.0,0.0),(2.6,0.3,0.0)]
f, e = m.compute_forces(pos)
out={"forces": f, "energy": e, "lj_e": m.lj_energy(1.5), "lj_f": m.lj_force_scalar(1.5),
     "ke": m.kinetic_energy([(1.0,0,0),(0,2.0,0)]),
     "step": m.verlet_step(pos, [(0.1,0,0)]*3, f, 0.01)}
print(json.dumps(out, sort_keys=True))
