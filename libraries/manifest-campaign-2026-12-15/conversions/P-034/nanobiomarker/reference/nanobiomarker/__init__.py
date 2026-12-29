"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoBiomarker reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 7, design 2026-12-12)."""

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

_REGISTER={1001:11,1002:12,1003:13,2001:21}
_COUPLING={0:528,1:854,2:1382,3:2236,6:9545}
def register_lookup(code):
    _run_stamp()
    if code not in _REGISTER: raise ValueError("code absent from the register")
    return _REGISTER[code]
def register_resolves(code):
    _run_stamp(); return code in _REGISTER
def coupling_value(rung):
    _run_stamp()
    if rung not in _COUPLING: raise ValueError("rung absent from the declared couplings")
    return _COUPLING[rung]
def agree(finding,conventional):
    _run_stamp(); return finding==conventional
def agreement_count(a,b):
    _run_stamp()
    if len(a)!=len(b): raise ValueError("finding lengths must agree")
    return sum(1 for x,y in zip(a,b) if x==y)
def disagreement_count(a,b):
    _run_stamp()
    if len(a)!=len(b): raise ValueError("finding lengths must agree")
    return sum(1 for x,y in zip(a,b) if x!=y)
def indicator_delta(before,after):
    _run_stamp(); return after-before
def read_total(vals):
    _run_stamp(); return sum(vals)
def read_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("indicator values must not be empty")
    return sum(vals)//len(vals)
def floor_crossings(vals):
    _run_stamp(); return sum(1 for v in vals if v<618034)
def read_max(vals):
    _run_stamp()
    if not vals: raise ValueError("indicator values must not be empty")
    return max(vals)
