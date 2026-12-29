import json
import mbuildfield as mb
c = mb.Compound()
o = c.add_particle("O", [0.0, 0.0, 0.0]); h1 = c.add_particle("H", [0.757, 0.586, 0.0])
h2 = c.add_particle("H", [-0.757, 0.586, 0.0]); c.add_bond(o, h1); c.add_bond(o, h2)
c.translate([0.5, 0.0, 1.0])
lo, hi = c.bounding_box()
out = {"n": c.n_particles, "bonds": c.n_bonds,
       "com": [round(v, 9) for v in c.center_of_mass()],
       "lo": lo, "hi": hi}
print(json.dumps(out, sort_keys=True))
