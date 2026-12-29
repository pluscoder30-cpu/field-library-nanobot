"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoSymmetry reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 12, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def angle_milli(i):
    _run_stamp()
    if i<0: raise ValueError("index must not be negative")
    return (i*137508)%360000
def unit_size(vals):
    _run_stamp()
    if not vals: return 0
    for p in range(1,len(vals)+1):
        if all(vals[i]==vals[i%p] for i in range(len(vals))): return p
    return len(vals)
def symmetry_present(vals):
    _run_stamp(); return len(vals)>1 and unit_size(vals)<len(vals)
def repeat_count(vals):
    _run_stamp()
    if not vals: return 0
    p=unit_size(vals); return (len(vals)+p-1)//p
def break_index(vals,period):
    _run_stamp()
    if period<=0: raise ValueError("period must be positive")
    for i in range(period,len(vals)):
        if vals[i]!=vals[i-period]: return i
    return -1
def symmetry_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
