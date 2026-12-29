"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoKinetics reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 17, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def _count_eq(vals,t): return sum(1 for v in vals if v==t)
def _diff_first(a,b):
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y: return i
    return -1 if len(a)==len(b) else min(len(a),len(b))
def _diff_count(a,b): return sum(1 for x,y in zip(a,b) if x!=y)
def _match_count(a,b): return sum(1 for x,y in zip(a,b) if x==y)

import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()

def rate_at(step,rung):
    _run_stamp()
    if step<1: raise ValueError("step below 1")
    if rung<0 or rung>9: raise ValueError("rung outside the ladder")
    return step*1000+rung*137

def rate_count(items):
    _run_stamp(); return len(items)

def rate_total(vals):
    _run_stamp(); return sum(vals)

def rate_max(vals):
    _run_stamp(); return max(vals) if vals else 0

def rate_min(vals):
    _run_stamp(); return min(vals) if vals else 0

def curve_total(series):
    _run_stamp(); return sum(series)

def quorum_passes(coherence):
    _run_stamp(); return coherence>=5618

def quorum_count(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def run_allowed(coherence):
    _run_stamp(); return coherence>=5618

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def rate_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))

def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
