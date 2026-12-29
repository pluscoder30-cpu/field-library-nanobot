import importlib.util, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(side):
    p = ROOT/side/"nanotopologyoptimizer"/"__init__.py"
    spec = importlib.util.spec_from_file_location("nanotopologyoptimizer_"+side, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
R, C = load("reference"), load("created")
POOL = [0,1,-1,7,5617,5618,5619,-5618,100,9000,2**53,2**53+1,2**62,-(2**53+1),-(2**62)]
LIST1 = ['nanotopologyoptimizer_count', 'nanotopologyoptimizer_total', 'nanotopologyoptimizer_max', 'nanotopologyoptimizer_min', 'nanotopologyoptimizer_mean', 'nanotopologyoptimizer_seal', 'topo_single_hop', 'topo_relay_reach', 'topo_unreached', 'topo_rewire_total']; SCALAR1 = ["gate_passes"]; LIST2 = ['topo_bridge_total', 'nanotopologyoptimizer_seal_pair']; SCALAR2 = ['nanotopologyoptimizer_pair_diff', 'nanotopologyoptimizer_floor_div']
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
# floor_div by zero (repair P-033): the five named dividends, both sides, type and message
for _a in (0,1,-5618,9007199254740993,4611686018427387904): check('nanotopologyoptimizer_floor_div', [_a, 0])
print("probe rows=%d disagreements=%d" % (rows, bad))
sys.exit(1 if bad else 0)
