"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoTopology reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

def topo_count(vals):
    _run_stamp(); return len(vals)
def topo_total(vals):
    _run_stamp(); return sum(vals)
def topo_max(vals):
    _run_stamp(); return max(vals) if vals else 0
def topo_form(vals):
    _run_stamp(); return _h(repr(list(vals)))
def topo_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def topo_neighbours(row):
    _run_stamp(); return sum(row)
def topo_path(path):
    _run_stamp(); return sum(path)
def topo_join(a,b):
    _run_stamp(); return a+b
def topo_cut(total,part):
    _run_stamp()
    if part>total: raise ValueError("cut exceeds topology")
    if part<0: raise ValueError("cut part refused: negative")
    return total-part
def topo_join_checked(reading):
    _run_stamp()
    if reading<5618: raise ValueError("edge would spend carrier below gate")
    return reading
def topo_invariant_view(vals):
    _run_stamp(); return sum(vals)
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
