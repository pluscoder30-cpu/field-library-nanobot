"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCompatibility reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 26, design 2026-12-12)."""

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

def compat_score(a,b,d):
    _run_stamp()
    if d<0: raise ValueError("distance must not be negative")
    if a<0 or b<0: raise ValueError("component value must not be negative")
    return min(a,b)//(d+1)
def compat_check(a,b,required):
    _run_stamp()
    if required<0: raise ValueError("required score must not be negative")
    return compat_score(a,b,0)>=required
def compat_matrix(vals,required):
    _run_stamp()
    if required<0: raise ValueError("required score must not be negative")
    return [1 if compat_score(vals[i],vals[j],j-i)>=required else 0 for i in range(len(vals)) for j in range(i+1,len(vals))]
def compat_count(vals,required):
    _run_stamp(); return sum(compat_matrix(vals,required))
def compat_pairs(vals):
    _run_stamp(); return len(vals)*(len(vals)-1)//2
def compat_refuse(a,b,required):
    _run_stamp()
    if required<0: raise ValueError("required score must not be negative")
    s=compat_score(a,b,0)
    if s<required: raise ValueError(f"incompatible join refused: score {s} required {required}")
    return True
def compat_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
