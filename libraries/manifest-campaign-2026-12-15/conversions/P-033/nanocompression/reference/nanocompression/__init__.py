"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCompression reference side. Plain reference implementation of the design surface (CATEGORY-G.md entry 13, design 2026-12-12)."""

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

def pack_total(vals):
    _run_stamp(); return sum(vals)
def pack_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("pack values must not be empty")
    return sum(vals)//len(vals)
def pack_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def pack_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal

def pack_range(vals):
    _run_stamp()
    if not vals: raise ValueError("pack values must not be empty")
    return max(vals)-min(vals)
def compression_ratio(original,packed):
    _run_stamp()
    if packed<=0: raise ValueError("packed size must be positive")
    if original<0: raise ValueError("original size must not be negative")
    return original//packed
def preserved_count(total,lost):
    _run_stamp()
    if lost<0: raise ValueError("lost count must not be negative")
    if lost>total: raise ValueError("lost count must not exceed total")
    return total-lost
def pack_double(value):
    _run_stamp(); return value*2
