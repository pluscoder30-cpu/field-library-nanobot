import importlib.util, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(side):
    p = ROOT/side/"nanopredict"/"__init__.py"
    spec = importlib.util.spec_from_file_location("nanopredict_"+side, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
R, C = load("reference"), load("created")
A = 2**53+1
POOL = [0,1,-1,7,5617,5618,5619,-5618,100,9000,2**53,2**53+1,2**62,-(2**53+1),-(2**62)]
LIST1 = ['predict_total', 'predict_mean_floor', 'predict_range', 'count_gated', 'first_gated', 'predict_seal'] + []
SCALAR1 = ['gate_passes']; LIST2 = ['predict_pair_seal'] + ['predict_residual_total']; SCALAR2 = ['predict_floor_div'] + ['predict_residual']; SCALAR3 = ['predict_band_passes'] + ['predict_projected']; LISTSCALAR = []
rng = random.Random(20261216); rows = 0; bad = 0
def run(m, fn, args):
    try: return ("ok", getattr(m, fn)(*args))
    except Exception as ex: return ("exc", type(ex).__name__, str(ex))
def lst(): return [rng.choice(POOL) for _ in range(rng.randrange(0,5))]
def check(fn, args):
    global rows, bad
    a, b = run(R, fn, args), run(C, fn, args); rows += 1
    if a != b: bad += 1; print("DIVERGE", fn, args, a, b)
for _ in range(200): check(rng.choice(LIST1), [lst()])
for _ in range(120): check(rng.choice(SCALAR1), [rng.choice(POOL)])
for _ in range(160): check(rng.choice(LIST2), [lst(), lst()])
for _ in range(160): check(rng.choice(SCALAR2), [rng.choice(POOL), rng.choice(POOL)])
for _ in range(160): check(rng.choice(SCALAR3), [rng.choice(POOL), rng.choice(POOL), rng.choice(POOL)])
for _ in range(120): check('update_total', [lst(), rng.choice(POOL)])
for _ in range(120): check('predict_floor_div', [rng.choice(POOL), rng.choice([1,2,3,-2,-3,7,5618])])
for _ in range(160):
    if LISTSCALAR: check(rng.choice(LISTSCALAR), [lst(), rng.choice(POOL)])
for vals in ([5,10],[A],[1,2,3],[]):
    rows += 2
    if R.predict_seal(vals) != C.predict_seal(vals): bad += 1; print("SEAL DIVERGE", vals)
    if not C.seal_matches(vals, R.predict_seal(vals)): bad += 1; print("SEAL X FAIL", vals)
    if not R.seal_matches(vals, C.predict_seal(vals)): bad += 1; print("SEAL X FAIL R", vals)
for _ in range(160): check('predict_band_count', [lst(), rng.choice(POOL), rng.choice(POOL)])
for _a in (0,1,-5618,9007199254740993,4611686018427387904):
    rows += 1
    _ra = run(R, "predict_floor_div", [_a, 0]); _cb = run(C, "predict_floor_div", [_a, 0])
    if _ra != _cb: bad += 1; print("DIVERGE floor_div zero", [_a, 0], _ra, _cb)
    rows += 1
    try: _rr = ("ok", _a//0)
    except Exception as _ex: _rr = ("exc", type(_ex).__name__, str(_ex))
    _cd = run(C, "_div", [_a, 0])
    if _rr != _cd: bad += 1; print("DIVERGE _div", [_a, 0], _rr, _cd)
print("probe rows=%d disagreements=%d" % (rows, bad))
sys.exit(1 if bad else 0)
