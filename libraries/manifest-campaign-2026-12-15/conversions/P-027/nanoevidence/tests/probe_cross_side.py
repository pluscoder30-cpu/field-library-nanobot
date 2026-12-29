"""Cross-side probe (repair P-027): a claim bound by one build must walk on the other.
Run: python3 probe_cross_side.py  -> prints PASS lines, exits 0 only if all cross-side checks hold.
"""
import importlib.util, pathlib, sys
here = pathlib.Path(__file__).resolve()
entry = here.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
C = load("created_nanoevidence", entry / "created" / "nanoevidence" / "__init__.py")
R = load("reference_nanoevidence", entry / "reference" / "nanoevidence" / "__init__.py")
checks = []
checks.append(("bind values agree receipt-body-1", C.evidence_bind(b"receipt-body-1") == R.evidence_bind(b"receipt-body-1")))
checks.append(("bind values agree x", C.evidence_bind(b"x") == R.evidence_bind(b"x")))
checks.append(("created-bound claim walks on reference", R.claim_walk({"receipt": b"receipt-body-1", "bound": C.evidence_bind(b"receipt-body-1")}) is True))
checks.append(("reference-bound claim walks on created", C.claim_walk({"receipt": b"receipt-body-1", "bound": R.evidence_bind(b"receipt-body-1")}) is True))
checks.append(("created-bound mismatched claim fails on reference", R.claim_walk({"receipt": b"receipt-body-2", "bound": C.evidence_bind(b"receipt-body-1")}) is False))
checks.append(("reference-bound mismatched claim fails on created", C.claim_walk({"receipt": b"receipt-body-2", "bound": R.evidence_bind(b"receipt-body-1")}) is False))
for name, ok in checks: print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(ok for _, ok in checks) else 1)
