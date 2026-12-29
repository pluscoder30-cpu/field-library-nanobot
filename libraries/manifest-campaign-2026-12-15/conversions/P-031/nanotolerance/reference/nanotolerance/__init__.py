"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoTolerance reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 24, design 2026-12-12)."""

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

def tolerance_declare(bound,source):
    _run_stamp()
    if source==0: raise ValueError("tolerance bound without source refused")
    if bound<0: raise ValueError("tolerance bound must not be negative")
    return bound
def tolerance_deviation(reading,nominal):
    _run_stamp(); return abs(reading-nominal)
def tolerance_check(reading,nominal,bound):
    _run_stamp()
    if bound<0: raise ValueError("tolerance bound must not be negative")
    return 1 if abs(reading-nominal)<=bound else 0
def tolerance_margin(reading,nominal,bound):
    _run_stamp()
    if bound<0: raise ValueError("tolerance bound must not be negative")
    return bound-abs(reading-nominal)
def tolerance_excess(reading,nominal,bound):
    _run_stamp()
    if bound<0: raise ValueError("tolerance bound must not be negative")
    e=abs(reading-nominal)-bound
    return e if e>0 else 0
def tolerance_carry(declared,carried):
    _run_stamp()
    if carried!=declared: raise ValueError(f"tolerance carry refused: declared {declared} carried {carried}")
    return carried
def check_many(readings,nominal,bound):
    _run_stamp()
    if bound<0: raise ValueError("tolerance bound must not be negative")
    return sum(1 for r in readings if abs(r-nominal)<=bound)
def first_outside(readings,nominal,bound):
    _run_stamp()
    if bound<0: raise ValueError("tolerance bound must not be negative")
    return next((i for i,r in enumerate(readings) if abs(r-nominal)>bound),-1)
def tolerance_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
