"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoWorld reference side. Plain reference implementation of the design surface (CATEGORY-F.md entry 1, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]

import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def record_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
def gate_passes(reading):
    _run_stamp(); return reading>=561800
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=561800)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=561800),-1)
def total(vals):
    _run_stamp(); return sum(vals)
def mean_floor(vals):
    _run_stamp()
    if not vals: raise ValueError("world values must not be empty")
    return sum(vals)//len(vals)
def max_value(vals):
    _run_stamp()
    if not vals: raise ValueError("world values must not be empty")
    return max(vals)
def min_value(vals):
    _run_stamp()
    if not vals: raise ValueError("world values must not be empty")
    return min(vals)
def _absdiff_total(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))
def _absdiff_max(a,b):
    return max([abs(x-y) for x,y in zip(a,b)] or [0])

def stage_rank(stage):
    _run_stamp()
    if stage<1: raise ValueError("stage index starts at 1")
    return stage-1
def stage_valid(stage):
    _run_stamp(); return stage>=1
def agents_count(vals):
    _run_stamp(); return sum(1 for v in vals if v!=0)
def standard_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def standard_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def reauthor_first_diff(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    for i in range(n):
        if a[i]!=b[i]: return i
    return -1 if len(a)==len(b) else n
def reauthor_diff_count(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    return sum(1 for i in range(n) if a[i]!=b[i])
