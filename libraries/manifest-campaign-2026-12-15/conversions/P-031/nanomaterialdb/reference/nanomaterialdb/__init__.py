"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoMaterialDB reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 25, design 2026-12-12)."""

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

def material_count(vals):
    _run_stamp(); return len(vals)
def material_total(vals):
    _run_stamp(); return sum(vals)
def material_max(vals):
    _run_stamp(); return max(vals) if vals else 0
def material_min(vals):
    _run_stamp(); return min(vals) if vals else 0
def material_get(vals,index):
    _run_stamp()
    if index<0 or index>=len(vals): raise ValueError("material index out of range")
    return vals[index]
def material_put(vals,value,source):
    _run_stamp()
    if source==0: raise ValueError("unsourced material entry refused")
    return list(vals)+[value]
def material_mean(vals):
    _run_stamp()
    if not vals: raise ValueError("material mean of empty record refused")
    return sum(vals)//len(vals)
def material_recompute(vals):
    _run_stamp(); return sum(vals)
def material_verify(vals,expected):
    _run_stamp(); return sum(vals)==expected
def material_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
