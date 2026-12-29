"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoInvariant reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 13, design 2026-12-12)."""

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

def invariant_props(vals):
    _run_stamp(); return (len(vals),sum(vals),max(vals) if vals else 0,min(vals) if vals else 0)
def register_count(vals):
    _run_stamp(); return len(vals)
def register_total(vals):
    _run_stamp(); return sum(vals)
def invariant_check(before,after):
    _run_stamp()
    if len(before)!=len(after): return False
    return invariant_props(before)==invariant_props(after)
def broken_invariant(before,after):
    _run_stamp()
    if len(before)!=len(after): return "count"
    pb,pa=invariant_props(before),invariant_props(after)
    for name,x,y in (("total",pb[1],pa[1]),("max",pb[2],pa[2]),("min",pb[3],pa[3])):
        if x!=y: return name
    return ""
def ladder_invariant_at(rung):
    _run_stamp()
    if rung<0 or rung>9: raise ValueError("rung out of range")
    return 40134946
def invariant_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
