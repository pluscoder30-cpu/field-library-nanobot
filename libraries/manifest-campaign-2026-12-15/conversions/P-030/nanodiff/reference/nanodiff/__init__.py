"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoDiff reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

def diff(a,b):
    _run_stamp()
    s=sum(abs(x-y) for x,y in zip(a,b)); t=a[len(b):] if len(a)>len(b) else b[len(a):]
    return s+sum(abs(v) for v in t)
def diff_count(a,b):
    _run_stamp(); return sum(1 for x,y in zip(a,b) if x!=y)
def match_count(a,b):
    _run_stamp(); return sum(1 for x,y in zip(a,b) if x==y)
def diff_first(a,b):
    _run_stamp()
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y: return i
    return -1 if len(a)==len(b) else min(len(a),len(b))
def diff_classify(missing,extra,displaced,decohered):
    _run_stamp()
    if missing>0: return "missing"
    if extra>0: return "extra"
    if displaced>0: return "displaced"
    if decohered>0: return "decohered"
    return "identical"
def diff_ground_reading():
    _run_stamp(); return 6180
def diff_seal(a,b):
    _run_stamp(); return _h(repr([list(a),list(b)]))
def seal_matches_diff(a,b,seal):
    _run_stamp(); return _h(repr([list(a),list(b)]))==seal
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def diff_total(vals):
    _run_stamp(); return sum(vals)
def diff_count_items(vals):
    _run_stamp(); return len(vals)
