
import json, phiflowfield as m
f=[0.0,0.0,1.0,0.0,0.0]; u=[0.5,0.5,0.5,0.5,0.5]
out={"grid": m.phi_grid(5, dx=0.5), "grad": m.gradient(f), "lap": m.laplacian(f),
     "adv": m.advect(f, u), "flow": m.flow_step(f, u), "pmean": m.pressure_mean(f),
     "ke": m.kinetic_energy(u), "wave": m.wave_step(f, f), "wenergy": round(m.wave_energy(f, [0.0]*5), 10),
     "total": m.total(f)}
print(json.dumps(out, sort_keys=True))
