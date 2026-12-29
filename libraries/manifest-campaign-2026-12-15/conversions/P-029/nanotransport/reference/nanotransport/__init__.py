"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoTransport reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 16, design 2026-12-12)."""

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

import math
PHI=1.6180339887498949
def fidelity(d,lam):
    _run_stamp()
    if lam<=0: raise ValueError("lambda must be positive")
    if d<0: raise ValueError("distance must be non-negative")
    return math.exp(-d/(PHI*lam))

def fidelity_milli(d,lam):
    _run_stamp(); return int(fidelity(d,lam)*10000)

def transport_coherence(coherence,d,lam):
    _run_stamp(); return (coherence*fidelity_milli(d,lam))//10000

def arrival_stands(coherence):
    _run_stamp(); return coherence>=5618

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def transport_count(items):
    _run_stamp(); return len(items)

def transport_total(vals):
    _run_stamp(); return sum(vals)

def diffuse_total(vals,steps):
    _run_stamp()
    if steps<0: raise ValueError("steps must be non-negative")
    return sum(v+steps for v in vals)

def plan_count(roster):
    _run_stamp(); return len(roster)

def plan_total(targets):
    _run_stamp(); return sum(targets)
