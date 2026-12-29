import importlib.util, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(side):
    p = ROOT/side/"nanodiscovery"/"__init__.py"
    spec = importlib.util.spec_from_file_location("nanodiscovery_"+side, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
R, C = load("reference"), load("created")
A = 2**53+1
POOL = [0,1,-1,7,5617,5618,5619,-5618,100,9000,2**53,2**53+1,2**62,-(2**53+1),-(2**62)]
LIST1 = ['discovery_total', 'discovery_mean_floor', 'count_gated', 'first_gated', 'discovery_seal']; SCALAR1 = ['gate_passes']; LIST2 = ['discovery_pair_seal']; SCALAR2 = []; SCALAR3 = ['control_passes', 'candidate_promotes']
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
    if SCALAR2: check(rng.choice(SCALAR2), [rng.choice(POOL), rng.choice(POOL)])
for _ in range(160):
    if SCALAR3: check(rng.choice(SCALAR3), [rng.choice(POOL), rng.choice(POOL), rng.choice(POOL)])
# cross-side seal interop
for vals in ([5,10],[A],[1,2,3],[]):
    rows += 2
    if R.discovery_seal(vals) != C.discovery_seal(vals): bad += 1; print("SEAL DIVERGE", vals)
    if not C.seal_matches(vals, R.discovery_seal(vals)): bad += 1; print("SEAL X FAIL", vals)
    if not R.seal_matches(vals, C.discovery_seal(vals)): bad += 1; print("SEAL X FAIL R", vals)
for _ in range(160):
    check(rng.choice(["flag_count","first_flag"]), [lst(), rng.choice(POOL)])
# division road by zero (repair P-033): reference road is the inline // of its surfaces; created road is _div — five named dividends, type and message
for _a in (0,1,-5618,9007199254740993,4611686018427387904):
    rows += 1
    try: _ra = ("ok", _a//0)
    except Exception as _ex: _ra = ("exc", type(_ex).__name__, str(_ex))
    _cb = run(C, "_div", [_a, 0])
    if _ra != _cb: bad += 1; print("DIVERGE _div", [_a, 0], _ra, _cb)
print("probe rows=%d disagreements=%d" % (rows, bad))
sys.exit(1 if bad else 0)
