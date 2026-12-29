"""Cross-side probe (repair P-027): spec_seal hash values must agree across builds.
Run: python3 probe_cross_side.py  -> prints PASS lines, exits 0 only if all cross-side checks hold.
"""
import importlib.util, pathlib, sys
here = pathlib.Path(__file__).resolve()
entry = here.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
C = load("created_nanoverify", entry / "created" / "nanoverify" / "__init__.py")
R = load("reference_nanoverify", entry / "reference" / "nanoverify" / "__init__.py")
checks = []
for plan in ([100, 200], [100, 200, 300, 400], [1, 2], []):
    checks.append((f"spec_seal hash agrees {plan}", C.spec_seal(plan)["hash"] == R.spec_seal(plan)["hash"]))
checks.append(("created seal compares done on reference", R.done_compare(C.spec_seal([100, 200]), [100, 200]) == ["held", "held"]))
checks.append(("reference seal compares done on created", C.done_compare(R.spec_seal([100, 200]), [100, 200]) == ["held", "held"]))
for name, ok in checks: print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(ok for _, ok in checks) else 1)
