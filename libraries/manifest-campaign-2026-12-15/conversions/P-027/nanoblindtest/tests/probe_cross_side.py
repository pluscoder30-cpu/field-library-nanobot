"""Cross-side probe (repair P-027): a seal produced by one build must open on the other.
Run: python3 probe_cross_side.py  -> prints PASS lines, exits 0 only if all cross-side checks hold.
"""
import importlib.util, pathlib, sys
here = pathlib.Path(__file__).resolve()
entry = here.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
C = load("created_nanoblindtest", entry / "created" / "nanoblindtest" / "__init__.py")
R = load("reference_nanoblindtest", entry / "reference" / "nanoblindtest" / "__init__.py")
checks = []
checks.append(("digest values agree answer-42", C.answer_seal("answer-42")["digest"] == R.answer_seal("answer-42")["digest"]))
checks.append(("digest values agree empty", C.answer_seal("")["digest"] == R.answer_seal("")["digest"]))
checks.append(("created seal opens on reference", R.open_seal(C.answer_seal("answer-42"), "answer-42") is True))
checks.append(("reference seal opens on created", C.open_seal(R.answer_seal("answer-42"), "answer-42") is True))
checks.append(("created seal refuses wrong answer on reference", R.open_seal(C.answer_seal("answer-42"), "answer-43") is False))
checks.append(("reference seal refuses wrong answer on created", C.open_seal(R.answer_seal("answer-42"), "answer-43") is False))
for name, ok in checks: print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(ok for _, ok in checks) else 1)
