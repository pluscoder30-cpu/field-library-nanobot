"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoEnzyme reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 5, design 2026-12-12)."""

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

def rate_total(rates):
    _run_stamp(); return sum(rates)
def rate_mean_floor(rates):
    _run_stamp()
    if not rates: raise ValueError("rates must not be empty")
    return sum(rates)//len(rates)
def coast_check(rate,gamma):
    _run_stamp()
    if gamma<=0: raise ValueError("gamma must be positive")
    return 1 if rate<gamma else 0
def gamma_crossings(rates,gamma):
    _run_stamp()
    if gamma<=0: raise ValueError("gamma must be positive")
    return sum(1 for v in rates if v<gamma)
def first_crossing(rates,gamma):
    _run_stamp()
    if gamma<=0: raise ValueError("gamma must be positive")
    return next((i for i,v in enumerate(rates) if v<gamma),-1)
def saturate(rate,cap):
    _run_stamp()
    if cap<0: raise ValueError("saturation cap must not be negative")
    return min(rate,cap)
def inhibit(rate,factor):
    _run_stamp()
    if factor<0: raise ValueError("inhibition factor must not be negative")
    return rate*factor//1000000
def species_total(counts):
    _run_stamp(); return sum(counts)
def kinetics_delta(before,after):
    _run_stamp(); return after-before
def rate_max(rates):
    _run_stamp()
    if not rates: raise ValueError("rates must not be empty")
    return max(rates)
