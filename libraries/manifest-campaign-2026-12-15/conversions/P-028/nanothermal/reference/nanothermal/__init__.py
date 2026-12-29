"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoThermal reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 2, design 2026-12-12)."""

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

def window_count(items):
    _run_stamp(); return len(items)

def standing_total(vals):
    _run_stamp(); return sum(vals)

def standing_max(vals):
    _run_stamp(); return max(vals) if vals else 0

def standing_min(vals):
    _run_stamp(); return min(vals) if vals else 0

def standing_spread(vals):
    _run_stamp(); return (max(vals)-min(vals)) if vals else 0

def thermal_gate(reading):
    _run_stamp(); return reading>=5618

def count_in_band(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_in_band(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def drift_total(vals):
    _run_stamp(); return sum(vals)

def couple_gap(a,b):
    _run_stamp(); return sum(a)-sum(b)

def drift_balanced(vals):
    _run_stamp(); return sum(vals)==0
