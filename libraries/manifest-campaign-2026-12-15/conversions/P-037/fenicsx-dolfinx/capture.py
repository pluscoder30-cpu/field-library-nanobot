
import json, dolfinxfield as m
u=m.solve_poisson(9)
out={"u": u, "max": m.max_nodal(u), "err9": m.l2_error(9), "err19": m.l2_error(19),
     "stiff": m.assemble_stiffness(4, 0.25), "interp": m.interpolate(4, lambda x: x*x)}
print(json.dumps(out, sort_keys=True))
