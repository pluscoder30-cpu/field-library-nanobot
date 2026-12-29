
import json, freesasafield as m
pos=[(0.0,0.0,0.0),(2.5,0.0,0.0),(5.0,0.0,0.0)]; els=["C","C","O"]
out={"per_atom": m.per_atom_sasa(pos, els), "total": m.total_sasa(pos, els),
     "free_c": m.free_atom_sasa("C"), "single": m.atom_sasa((0,0,0), 1.7, [])}
print(json.dumps(out, sort_keys=True))
