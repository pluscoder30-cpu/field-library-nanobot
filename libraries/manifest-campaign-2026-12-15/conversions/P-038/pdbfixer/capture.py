
import json, pdbfixerfield as m
RES = [("ALA", ["N", "CA", "C"]), ("GLY", ["N", "CA", "C", "O"]), ("MSE", ["N", "CA"]), ("SER", ["N", "CA", "C", "O", "CB", "OG"])]
ATOMS = [("ALA", "N", "N", 0.0, 0.0, 0.0), ("ALA", "CA", "C", 1.5, 0.0, 0.0), ("HOH", "O", "O", 3.0, 3.0, 3.0), ("LIG", "C1", "C", 5.0, 5.0, 5.0)]
out = {"missing": {str(k): v for k, v in m.find_missing_atoms(RES).items()},
       "nonstandard": m.find_nonstandard(RES), "kept": len(m.remove_heterogens(ATOMS)),
       "kept_water": len(m.remove_heterogens(ATOMS, keep_water=True)),
       "centre": m.structure_centre(ATOMS), "count": m.count_atoms(ATOMS)}
print(json.dumps(out, sort_keys=True))
