import json, mujocofield as mf
p, v = mf.step([0., 0., 10., 1., 1., 1.], [0., 0., 0., 1., 0., 0.], [0., 0., -9.81, 0., 0., 0.], [1.0, 2.0], 0.5)
out = {"p": [round(x, 10) for x in p], "v": [round(x, 10) for x in v], "ke": round(mf.kinetic_energy(v, [1.0, 2.0]), 10), "act": mf.actuator_forces([1.0, 2.0], [10.0, 5.0]), "contact": [round(x, 10) for x in mf.contact_forces([0.0, 0.5, 1.0])]}
print(json.dumps(out, sort_keys=True))
