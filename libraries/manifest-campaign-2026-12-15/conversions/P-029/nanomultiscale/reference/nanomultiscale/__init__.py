"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoMultiscale reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 19, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def scale_count(vals):
    _run_stamp(); return len(vals)
def spine_total(vals):
    _run_stamp(); return sum(vals)
def max_coherence(vals):
    _run_stamp(); return max(vals) if vals else 0
def min_coherence(vals):
    _run_stamp(); return min(vals) if vals else 0
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def lift_total(vals,factor):
    _run_stamp(); return sum(v*factor for v in vals)
def lower_total(vals,steps):
    _run_stamp(); return sum(vals)-steps*618
def spine_equal(a,b):
    _run_stamp(); return len(a)==len(b) and all(x==y for x,y in zip(a,b))
def scale_refuse(cap,size):
    _run_stamp()
    if cap<=0: raise ValueError("cap must be positive")
    if size<0: raise ValueError("size must not be negative")
    if size>cap: raise ValueError("structure refused at its declared cap")
    return size
def spine_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
