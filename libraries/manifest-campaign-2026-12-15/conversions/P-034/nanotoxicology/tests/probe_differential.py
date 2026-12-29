import importlib.util, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(side):
    p = ROOT/side/"nanotoxicology"/"__init__.py"
    spec = importlib.util.spec_from_file_location("nanotoxicology_"+side, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
R, C = load("reference"), load("created")
A = 2**53+1
POOL = [0,1,-1,7,5617,5618,5619,-5618,100,9000,2**53,2**53+1,2**62,-(2**53+1),-(2**62)]
LIST1 = ['exposure_total', 'exposure_mean_floor', 'exposure_range', 'count_gated', 'first_gated', 'exposure_seal']; SCALAR1 = ['gate_passes']; LIST2 = ['exposure_pair_seal']; SCALAR2 = ['exposure_floor_div']; SCALAR3 = ['threshold_passes']
rng = random.Random(20261216); rows = 0; bad = 0
def run(m, fn, args):
    try: return ("ok", getattr(m, fn)(*args))
    except Exception as ex: return ("exc", type(ex).__name__, str(ex))
def lst(): return [rng.choice(POOL) for _ in range(rng.randrange(0,5))]
def check(fn, args):
    global rows, bad
    a, b = run(R, fn, args), run(C, fn, args); rows += 1
    if a != b: bad += 1; print("DIVERGE", fn, args, a, b)
for _ in range(200):
    if LIST1: check(rng.choice(LIST1), [lst()])
for _ in range(120):
    if SCALAR1: check(rng.choice(SCALAR1), [rng.choice(POOL)])
for _ in range(120):
    if LIST2: check(rng.choice(LIST2), [lst(), lst()])
for _ in range(160):
    if SCALAR2: check(rng.choice(SCALAR2), [lst() if rng.random()<0.5 else rng.choice(POOL), rng.choice(POOL)] if False else [rng.choice(POOL), rng.choice(POOL)])
for _ in range(160):
    if SCALAR3: check(rng.choice(SCALAR3), [rng.choice(POOL), rng.choice(POOL), rng.choice(POOL)])
for _ in range(120):
    check('update_total', [lst(), rng.choice(POOL)])
for _ in range(120):
    check('exposure_floor_div', [rng.choice(POOL), rng.choice([1,2,3,-2,-3,7,5618])])
for vals in ([5,10],[A],[1,2,3],[]):
    rows += 2
    if R.exposure_seal(vals) != C.exposure_seal(vals): bad += 1; print("SEAL DIVERGE", vals)
    if not C.seal_matches(vals, R.exposure_seal(vals)): bad += 1; print("SEAL X FAIL", vals)
    if not R.seal_matches(vals, C.exposure_seal(vals)): bad += 1; print("SEAL X FAIL R", vals)
for _ in range(160):
    check(rng.choice(["threshold_count"]), [lst(), rng.choice(POOL), rng.choice(POOL)])
for _a in (0,1,-5618,9007199254740993,4611686018427387904):
    rows += 1
    _ra = run(R, "exposure_floor_div", [_a, 0]); _cb = run(C, "exposure_floor_div", [_a, 0])
    if _ra != _cb: bad += 1; print("DIVERGE floor_div zero", [_a, 0], _ra, _cb)
    rows += 1
    try: _rr = ("ok", _a//0)
    except Exception as _ex: _rr = ("exc", type(_ex).__name__, str(_ex))
    _cd = run(C, "_div", [_a, 0])
    if _rr != _cd: bad += 1; print("DIVERGE _div", [_a, 0], _rr, _cd)
print("probe rows=%d disagreements=%d" % (rows, bad))
sys.exit(1 if bad else 0)
