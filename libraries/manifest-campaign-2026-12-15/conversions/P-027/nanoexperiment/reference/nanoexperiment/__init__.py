"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoExperiment reference side. Plain reference implementation of the design surface (CATEGORY-D.md entry 1, design 2026-12-12)."""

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

def declare_count(items):
    _run_stamp(); return len(items)

def carrier_total(vals):
    _run_stamp(); return sum(vals)

def max_bar(vals):
    _run_stamp(); return max(vals) if vals else 0

def min_bar(vals):
    _run_stamp(); return min(vals) if vals else 0

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def artefact_total(vals):
    _run_stamp(); return sum(vals)

def stage_count(items):
    _run_stamp(); return len(items)

def run_total(vals):
    _run_stamp(); return sum(vals)

def paired_gap(field_vals,static_vals):
    _run_stamp(); return sum(field_vals)-sum(static_vals)

def reckon_balanced(vals):
    _run_stamp(); return sum(vals)==0
