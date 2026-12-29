
import json, foyerfield as m
els=["C","H","H","H","H","O"]; bc=[4,1,1,1,1,1]
out={"types": m.type_atoms(els, bc), "ff": m.apply_forcefield(els, bc),
     "counts": m.count_types(m.type_atoms(els, bc)), "p": m.forcefield_params("opls_135")}
print(json.dumps(out, sort_keys=True))
