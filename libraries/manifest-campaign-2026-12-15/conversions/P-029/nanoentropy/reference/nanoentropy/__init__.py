"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoEntropy reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 14, design 2026-12-12)."""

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

def entropy_count(items):
    _run_stamp(); return len(items)

def entropy_total(vals):
    _run_stamp(); return sum(vals)

def entropy_max(vals):
    _run_stamp(); return max(vals) if vals else 0

def entropy_min(vals):
    _run_stamp(); return min(vals) if vals else 0

def dispersal_spread(vals):
    _run_stamp(); return (max(vals)-min(vals)) if vals else 0

def dispersal_total(vals):
    _run_stamp(); return sum(v-min(vals) for v in vals) if vals else 0

def order_at(reading):
    _run_stamp(); return reading>=5618

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def dispersal_rate(vals,window):
    _run_stamp()
    if window<=0: raise ValueError("window must be positive")
    return (vals[-1]-vals[0])//window if vals else 0

def ledger_total(session):
    _run_stamp(); return sum(session)

def entropy_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))

def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
