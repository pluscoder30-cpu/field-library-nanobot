"""Differential probe (not part of the harness battery): created vs reference
over the full NanoFractal surface, incl. the audit's ladder probes to n=200.
Run: python3 probe_ladder_exact.py <created_dir> <reference_dir> — loads each
side in a subprocess-free fresh import by path juggling is unsafe, so this
script is run twice by the repair worker, once per side, printing JSON lines;
the worker diffs the two outputs. Simpler: it takes the side dir as argv[1].
"""
import importlib.util, json, sys
spec = importlib.util.spec_from_file_location("nf_side", sys.argv[1] + "/nanofractal/__init__.py")
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
out = {}
out["ladder"] = {str(n): S.ladder_term(n) for n in list(range(0, 201))}
out["recursion"] = {str(n): S.recursion_holds(n) for n in range(2, 201)}
out["surface"] = {
    "count": S.pattern_count([7, 7, 7]), "total": S.pattern_total([7, 7, 7]),
    "total_empty": S.pattern_total([]), "max": S.max_value([9000, 9000, 100]),
    "min": S.min_value([100, 100]), "max_empty": S.max_value([]),
    "gate": [S.gate_passes(v) for v in (5617, 5618, 5619)],
    "count_gated": S.count_gated([5617, 5618, 5619]),
    "first_gated_none": S.first_gated([100]), "first_gated": S.first_gated([5618]),
    "similar": [S.self_similar([1, 2], [1, 2]), S.self_similar([1, 2], [1, 2, 0]),
                S.self_similar([1, 2, 0], [1, 2]), S.self_similar([], []), S.self_similar([3], [4])],
    "seal": S.fractal_seal([5618, 9000]), "seal_empty": S.fractal_seal([]),
}
out["seal_match"] = S.seal_matches([5618, 9000], out["surface"]["seal"])
out["seal_tamper"] = S.seal_matches([5618], out["surface"]["seal"])
for fn, arg, msg in (("ladder_term", -1, "rung must not be negative"),
                     ("ladder_term", -100, "rung must not be negative"),
                     ("recursion_holds", 0, "recursion needs n of at least 2"),
                     ("recursion_holds", 1, "recursion needs n of at least 2"),
                     ("recursion_holds", -5, "recursion needs n of at least 2")):
    try:
        getattr(S, fn)(arg); out[f"refuse_{fn}_{arg}"] = "NO-RAISE"
    except ValueError as e:
        out[f"refuse_{fn}_{arg}"] = f"ValueError: {e}" if str(e) == msg else f"WRONG-MSG: {e}"
print(json.dumps(out, sort_keys=True))
