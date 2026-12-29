"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoParallelWorlds reference side. Plain reference implementation of the design surface (CATEGORY-F.md entry 12, design 2026-12-12)."""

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
def par_total(vals):
    _run_stamp(); return sum(vals)
def par_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("par values must not be empty")
    return sum(vals)//len(vals)
def par_floor_div(a,b):
    _run_stamp(); return a//b
def par_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def par_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
def par_range(vals):
    _run_stamp()
    if not vals: raise ValueError("par values must not be empty")
    return max(vals)-min(vals)
def par_band_count(vals,low,high):
    _run_stamp()
    if high<low: raise ValueError("band interval must not be inverted")
    return sum(1 for v in vals if low<=v<=high)
def par_band_passes(reading,low,high):
    _run_stamp()
    if high<low: raise ValueError("band interval must not be inverted")
    return low<=reading<=high
def update_total(vals,reading):
    _run_stamp(); return sum(vals)+reading

def par_combined_total(a,b):
    _run_stamp(); return sum(a)+sum(b)
def par_first_divergence(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    for i in range(n):
        if a[i]!=b[i]: return i
    return -1 if len(a)==len(b) else n
def par_match_count(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    return sum(1 for i in range(n) if a[i]==b[i])
