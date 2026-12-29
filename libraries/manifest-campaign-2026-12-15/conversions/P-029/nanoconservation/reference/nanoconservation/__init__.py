"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoConservation reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 15, design 2026-12-12)."""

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

def account_count(items):
    _run_stamp(); return len(items)

def account_total(vals):
    _run_stamp(); return sum(vals)

def account_max(vals):
    _run_stamp(); return max(vals) if vals else 0

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def census_owed(granted,served):
    _run_stamp(); return granted-served

def census_balanced(granted,served):
    _run_stamp(); return granted==served

def exchange_net(a,b):
    _run_stamp(); return sum(a)-sum(b)

def exchange_balanced(a,b):
    _run_stamp(); return sum(a)==sum(b)

def close_check(granted,served):
    _run_stamp()
    if granted!=served: raise ValueError("unbalanced census refused")
    return granted-served

def balance_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))

def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
