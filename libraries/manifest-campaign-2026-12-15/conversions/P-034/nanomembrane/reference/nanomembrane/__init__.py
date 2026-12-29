"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoMembrane reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 3, design 2026-12-12)."""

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

def transport_flux(coeff,carrier):
    _run_stamp()
    if coeff<0: raise ValueError("transport coefficient must not be negative")
    return coeff*carrier//1000000
def flux_per_unit(total,units):
    _run_stamp()
    if units<=0: raise ValueError("units must be positive")
    return total//units
def gate_state(reading):
    _run_stamp()
    if reading>=563263: return 2
    if reading>=561800: return 1
    return 0
def permits(coeff):
    _run_stamp(); return coeff>=500000
def count_open(readings):
    _run_stamp(); return sum(1 for v in readings if v>=563263)
def first_open(readings):
    _run_stamp(); return next((i for i,v in enumerate(readings) if v>=563263),-1)
def integrity_delta(before,after):
    _run_stamp(); return after-before
def integrity_ok(before,after):
    _run_stamp(); return after>=before
def thickness_total(layers):
    _run_stamp(); return sum(layers)
def thickness_mean_floor(layers):
    _run_stamp()
    if not layers: raise ValueError("membrane layers must not be empty")
    return sum(layers)//len(layers)
