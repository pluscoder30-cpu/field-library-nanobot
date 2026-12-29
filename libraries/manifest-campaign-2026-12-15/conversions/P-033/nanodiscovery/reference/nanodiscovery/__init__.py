"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoDiscovery reference side. Plain reference implementation of the design surface (CATEGORY-G.md entry 14, design 2026-12-12)."""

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

def discovery_total(vals):
    _run_stamp(); return sum(vals)
def discovery_mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("discovery values must not be empty")
    return sum(vals)//len(vals)
def discovery_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def discovery_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal

def flag_count(vals,threshold):
    _run_stamp(); return sum(1 for v in vals if v>=threshold)
def first_flag(vals,threshold):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=threshold),-1)
def control_passes(blank,spike,threshold):
    _run_stamp(); return blank<threshold and spike>=threshold
def candidate_promotes(score,blank,threshold):
    _run_stamp(); return score>=threshold and blank<threshold
