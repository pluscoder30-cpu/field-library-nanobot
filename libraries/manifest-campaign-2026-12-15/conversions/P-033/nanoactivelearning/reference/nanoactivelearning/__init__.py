"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoActiveLearning reference side. Plain reference implementation of the design surface (CATEGORY-G.md entry 9, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))

def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def learning_total(vals):
    _run_stamp(); return sum(vals)
def learning_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("learning values must not be empty")
    return sum(vals)//len(vals)
def learning_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def learning_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal

def gap_score(value,target):
    _run_stamp(); return max(target-value,0)
def select_experiment(gaps):
    _run_stamp()
    if not gaps: raise ValueError("gaps must not be empty")
    return max(range(len(gaps)),key=lambda i:gaps[i])
def teach_gain(before,after):
    _run_stamp(); return after-before
def intake_matches(expected,actual):
    _run_stamp(); return len(expected)==len(actual) and all(a==b for a,b in zip(expected,actual))
