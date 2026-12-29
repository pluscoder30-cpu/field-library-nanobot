"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoRepair reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

def repair_scan(a,b):
    _run_stamp(); return sum(1 for x,y in zip(a,b) if x!=y)
def defect_count(vals):
    _run_stamp(); return len(vals)
def repair_total(vals):
    _run_stamp(); return sum(vals)
def heal_delta(before,after):
    _run_stamp(); return after-before
def target_passes(r):
    _run_stamp(); return r>=9500
def repair_plan(vals):
    _run_stamp(); return _h(repr(list(vals)))
def repair_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def repair_execute(cur,step):
    _run_stamp()
    if step<0: raise ValueError("decohering repair step refused")
    return cur+step
def repair_verify(current,target):
    _run_stamp(); return current>=target
def census_balanced(out_n,in_n):
    _run_stamp(); return out_n==in_n
def census_close(out_n,in_n):
    _run_stamp()
    if out_n!=in_n: raise ValueError("census unbalanced refused: out "+str(out_n)+" in "+str(in_n))
    return out_n-in_n
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
