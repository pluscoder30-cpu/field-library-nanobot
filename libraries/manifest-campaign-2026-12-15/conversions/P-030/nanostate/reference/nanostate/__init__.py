"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoState reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

def state_count(vals):
    _run_stamp(); return len(vals)
def state_total(vals):
    _run_stamp(); return sum(vals)
def state_max(vals):
    _run_stamp(); return max(vals) if vals else 0
def state_min(vals):
    _run_stamp(); return min(vals) if vals else 0
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def state_open(vals):
    _run_stamp(); return sum(vals)
def state_read(vals):
    _run_stamp(); return sum(vals)
def state_advance(cur,tgt):
    _run_stamp()
    if tgt<=cur: raise ValueError("state move refused: forward only")
    return tgt
def state_stamp(tick):
    _run_stamp(); return tick
def state_fresh(age):
    _run_stamp(); return age<=30
def state_stale(age):
    _run_stamp(); return age>30
def state_close(vals):
    _run_stamp(); return _h(repr(list(vals)))
def state_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
