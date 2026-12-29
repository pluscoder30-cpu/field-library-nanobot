import json
import matminerfield as mf
out = {f: {k: round(v, 9) for k, v in mf.featurize(f).items()}
       for f in ("Fe2O3", "LiCoO2", "Si")}
out["mass_H2O"] = round(mf.formula_mass("H2O"), 9)
print(json.dumps(out, sort_keys=True))
