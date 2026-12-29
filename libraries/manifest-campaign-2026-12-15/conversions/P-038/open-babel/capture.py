import json, hashlib
import openbabelfield as ob
WATER_XYZ = """3
water
O 0.000000 0.000000 0.000000
H 0.757000 0.586000 0.000000
H -0.757000 0.586000 0.000000"""
m = ob.read_xyz(WATER_XYZ)
mol = m.to_mol()
out = {"formula": m.formula(), "weight": round(m.molecular_weight(), 9),
       "mol_sha": hashlib.sha256(mol.encode()).hexdigest()[:16],
       "xyz_sha": hashlib.sha256(m.to_xyz().encode()).hexdigest()[:16]}
print(json.dumps(out, sort_keys=True))
