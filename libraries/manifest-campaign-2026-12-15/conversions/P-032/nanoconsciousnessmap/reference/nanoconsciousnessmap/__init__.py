"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoConsciousnessMap reference side. Plain reference implementation of the design surface (CATEGORY-A.md entry 18, design 2026-12-12)."""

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

def _legs(k,o,b):
    if not k: raise ValueError("map refused: knowledge leg missing")
    if not o: raise ValueError("map refused: observations leg missing")
    if not b: raise ValueError("map refused: objectives leg missing")
def map_total(k,o,b):
    _run_stamp(); _legs(k,o,b); return sum(k)+sum(o)+sum(b)
def map_count(k,o,b):
    _run_stamp(); _legs(k,o,b); return len(k)+len(o)+len(b)
def collective_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("map values must not be empty")
    return sum(vals)//len(vals)
def map_seal(k,o,b):
    _run_stamp(); _legs(k,o,b); return _h(repr([list(k),list(o),list(b)]))
def map_seal_matches(k,o,b,seal):
    _run_stamp(); _legs(k,o,b); return _h(repr([list(k),list(o),list(b)]))==seal
def map_single_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
