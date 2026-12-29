"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoBoundary reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 15, design 2026-12-12)."""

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

def _need(a,b):
    if not a or not b: raise ValueError("boundary needs both sides")
def boundary_form(a,b):
    _run_stamp(); _need(a,b); return sum(min(x,y) for x,y in zip(a,b))
def boundary_flux(a,b):
    _run_stamp(); _need(a,b); return sum(max(x-y,0) for x,y in zip(a,b))
def interface_count(a,b):
    _run_stamp(); _need(a,b); return min(len(a),len(b))
def boundary_check(a,b,required):
    _run_stamp()
    if required<0: raise ValueError("required strength must not be negative")
    return boundary_form(a,b)>=required
def boundary_balanced(a,b):
    _run_stamp(); return boundary_flux(a,b)==boundary_flux(b,a)
def boundary_seal(a,b):
    _run_stamp(); return _h(repr([list(a),list(b)]))
def seal_matches(a,b,seal):
    _run_stamp(); return _h(repr([list(a),list(b)]))==seal
