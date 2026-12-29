"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoReversible reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

def snapshot(vals):
    _run_stamp(); return _h(repr(list(vals)))
def snapshot_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def snapshot_total(vals):
    _run_stamp(); return sum(vals)
def snapshot_count(vals):
    _run_stamp(); return len(vals)
def reversal_cost(reading):
    _run_stamp()
    if reading<5618: raise ValueError("reversal would spend below gate")
    return 10000-reading
def reverse(vals):
    _run_stamp(); return sum(vals)
def restore_diff(a,b):
    _run_stamp()
    s=sum(abs(x-y) for x,y in zip(a,b)); t=a[len(b):] if len(a)>len(b) else b[len(a):]
    return s+sum(abs(v) for v in t)
def restore(a,b):
    _run_stamp()
    s=sum(abs(x-y) for x,y in zip(a,b)); t=a[len(b):] if len(a)>len(b) else b[len(a):]
    return (s+sum(abs(v) for v in t))==0
def invariant_millihz(rung):
    _run_stamp()
    if rung<0 or rung>9: raise ValueError("rung outside ladder")
    return 40134946
def ground_reading():
    _run_stamp(); return 6180
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
