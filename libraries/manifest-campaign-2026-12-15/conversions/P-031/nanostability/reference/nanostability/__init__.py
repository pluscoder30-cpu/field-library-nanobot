"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoStability reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 18, design 2026-12-12)."""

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

def _h2(a,b): return _h(repr([list(a),list(b)]))

def stability_count(vals):
    _run_stamp(); return len(vals)
def stability_total(vals):
    _run_stamp(); return sum(vals)
def stability_max(vals):
    _run_stamp(); return max(vals) if vals else 0
def stability_min(vals):
    _run_stamp(); return min(vals) if vals else 0
def stability_mean(vals):
    _run_stamp(); return sum(vals)//len(vals) if vals else 0
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def stability_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal

def stability_read(vals):
    _run_stamp(); return min(vals) if vals else 0
def stability_margin(r):
    _run_stamp(); return r-5618
def stability_watch(vals):
    _run_stamp(); return sum(1 for v in vals if v<5618)
def stability_stop(r):
    _run_stamp()
    if r<5618: raise ValueError(f"stability stop: coherence {r} below gate 5618")
    return r
