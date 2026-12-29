"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoLearning reference side. Plain reference implementation of the design surface (CATEGORY-A.md entry 12, design 2026-12-12)."""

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

def learning_step(weight,pattern):
    _run_stamp(); return weight+(pattern*618)//1000
def coupling_total(vals):
    _run_stamp(); return sum(vals)
def coupling_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("coupling values must not be empty")
    return sum(vals)//len(vals)
def validated_update(weight,pattern,validated):
    _run_stamp()
    if validated not in (0,1): raise ValueError("validation flag must be 0 or 1")
    if validated==0: raise ValueError("unvalidated outcome refused: no update lands")
    return weight+(pattern*618)//1000
def hold_passes(reading):
    _run_stamp(); return reading>=5618
def adopted_count(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def learning_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def learning_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
