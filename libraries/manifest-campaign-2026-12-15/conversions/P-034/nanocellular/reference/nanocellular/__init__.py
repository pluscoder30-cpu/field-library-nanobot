"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCellular reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 2, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def record_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
def gate_passes(reading):
    _run_stamp(); return reading>=561800
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=561800)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=561800),-1)

def voxel_total(dims):
    _run_stamp()
    if len(dims)!=3: raise ValueError("grid dimensions must be three")
    for d in dims:
        if d<0: raise ValueError("grid dimension must not be negative")
    return dims[0]*dims[1]*dims[2]
def boundary_count(dims):
    _run_stamp()
    if len(dims)!=3: raise ValueError("grid dimensions must be three")
    for d in dims:
        if d<=0: raise ValueError("grid dimension must be positive")
    inner=(dims[0]-2)*(dims[1]-2)*(dims[2]-2) if all(d>2 for d in dims) else 0
    return dims[0]*dims[1]*dims[2]-inner
def cap_check(count):
    _run_stamp()
    if count<0: raise ValueError("voxel count must not be negative")
    return count<=6000000
def agent_total(counts):
    _run_stamp(); return sum(counts)
def agent_mean_floor(counts):
    _run_stamp()
    if not counts: raise ValueError("agent counts must not be empty")
    return sum(counts)//len(counts)
def agent_max(counts):
    _run_stamp()
    if not counts: raise ValueError("agent counts must not be empty")
    return max(counts)
def subfloor_count(vals):
    _run_stamp(); return sum(1 for v in vals if v<618034)
def interact_score(a,b):
    _run_stamp(); return (a+b)//2
def interact_delta(a,b):
    _run_stamp(); return a-b
def environment_total(fields):
    _run_stamp(); return sum(fields)
