"""Cross-side probe (repair P-027): a chain sealed by one build must verify clean on the other.
Run: python3 probe_cross_side.py  -> prints PASS lines, exits 0 only if all cross-side checks hold.
"""
import importlib.util, pathlib, sys
here = pathlib.Path(__file__).resolve()
entry = here.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
C = load("created_nanoledger", entry / "created" / "nanoledger" / "__init__.py")
R = load("reference_nanoledger", entry / "reference" / "nanoledger" / "__init__.py")
def chain(mod, n=3):
    c = []
    for i in range(n):
        c = mod.seal(c, {"model": "phi-bed-1", "body": f"reading-{i}"})["chain"]
    return c
cc, rc = chain(C), chain(R)
clean = {"gaps": 0, "broken": 0, "genesis_ok": True}
checks = []
checks.append(("GENESIS agrees", C.GENESIS == R.GENESIS))
checks.append(("first entry body_hash agrees", cc[0]["body_hash"] == rc[0]["body_hash"]))
checks.append(("first entry hash agrees", cc[0]["hash"] == rc[0]["hash"]))
checks.append(("3-entry chain hashes agree in full", [e["hash"] for e in cc] == [e["hash"] for e in rc]))
checks.append(("created chain verifies clean on reference", R.verify_chain(cc) == clean))
checks.append(("reference chain verifies clean on created", C.verify_chain(rc) == clean))
for name, ok in checks: print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(ok for _, ok in checks) else 1)
