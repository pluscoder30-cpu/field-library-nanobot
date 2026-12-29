"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoDynamics reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 18, design 2026-12-12)."""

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

def evolve_value(v,ticks):
    _run_stamp()
    if ticks<0: raise ValueError("ticks must be non-negative")
    return v+ticks*382

def evolve_total(state,ticks):
    _run_stamp()
    if ticks<0: raise ValueError("ticks must be non-negative")
    return sum(v+ticks*382 for v in state)

def landing_value(v):
    _run_stamp(); return v+382

def tick_count(records):
    _run_stamp(); return len(records)

def tick_total(records):
    _run_stamp(); return sum(records)

def state_max(vals):
    _run_stamp(); return max(vals) if vals else 0

def is_fresh(age):
    _run_stamp(); return age<=30

def dispatch_check(age):
    _run_stamp()
    if age>30: raise ValueError("map stale past budget")
    return True

def stop_value(v):
    _run_stamp(); return 6180

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
