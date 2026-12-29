
import json, fipyfield as m
v=[0.0,0.0,1.0,0.0,0.0]
out={"diff": m.diffuse(v, steps=5), "flux": m.face_fluxes([1.0,0.5,0.25]),
     "mass": m.total_mass(v), "steady": m.steady_state(5), "max": m.max_value(v)}
print(json.dumps(out, sort_keys=True))
