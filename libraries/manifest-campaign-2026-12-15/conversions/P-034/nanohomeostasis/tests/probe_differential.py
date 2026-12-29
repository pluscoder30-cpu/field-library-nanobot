import importlib.util, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(side):
    p = ROOT/side/"nanohomeostasis"/"__init__.py"
    spec = importlib.util.spec_from_file_location("nanohomeostasis"+"_"+side, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
R, C = load("reference"), load("created")
A = 2**53+1
POOL = [0,1,-1,7,5617,5618,5619,-5618,561799,561800,561801,563262,563263,618033,618034,950000,100,9000,2**53,2**53+1,2**62,-(2**53+1),-(2**62)]
LIST1 = ['state_total', 'state_mean_floor', 'record_seal', 'count_gated', 'first_gated']; SCALAR1 = ['gate_passes', 'target_of', 'floor_of', 'crit_of', 'governor_read']; LIST2 = ['pair_seal']; SCALAR2 = ['correction', 'coast_check']; SCALAR3 = []
rng = random.Random(20261216); rows = 0; bad = 0
def run(m, fn, args):
    try: return ("ok", getattr(m, fn)(*args))
    except Exception as ex: return ("exc", type(ex).__name__, str(ex))
def lst(): return [rng.choice(POOL) for _ in range(rng.randrange(0,5))]
def check(fn, args):
    global rows, bad
    a, b = run(R, fn, args), run(C, fn, args); rows += 1
    if a != b: bad += 1; print("DIVERGE", fn, args, a, b)
for _ in range(240):
    if LIST1: check(rng.choice(LIST1), [lst()])
for _ in range(140):
    if SCALAR1: check(rng.choice(SCALAR1), [rng.choice(POOL)])
for _ in range(160):
    if LIST2: check(rng.choice(LIST2), [lst(), lst()])
for _ in range(200):
    if SCALAR2: check(rng.choice(SCALAR2), [rng.choice(POOL), rng.choice(POOL)])
for _ in range(120):
    if SCALAR3: check(rng.choice(SCALAR3), [rng.choice(POOL), rng.choice(POOL), rng.choice(POOL)])
for _ in range(120): check('carry_after', [rng.choice(POOL), rng.choice([0,1,2,5,776,-1])])
for _ in range(60): check('crossing_count', [lst(), rng.choice(POOL)])

for vals in ([5,10],[A],[1,2,3],[]):
    rows += 2
    if R.record_seal(vals) != C.record_seal(vals): bad += 1; print("SEAL DIVERGE", vals)
    if not C.seal_matches(vals, R.record_seal(vals)): bad += 1; print("SEAL X FAIL", vals)
    if not R.seal_matches(vals, C.record_seal(vals)): bad += 1; print("SEAL X FAIL R", vals)
for _a in (0,1,-5618,9007199254740993,4611686018427387904):
    rows += 1
    try: _ra = ("ok", _a//0)
    except Exception as _ex: _ra = ("exc", type(_ex).__name__, str(_ex))
    _cb = run(C, "_div", [_a, 0])
    if _ra != _cb: bad += 1; print("DIVERGE _div", [_a, 0], _ra, _cb)
print("probe rows=%d disagreements=%d" % (rows, bad))
sys.exit(1 if bad else 0)
