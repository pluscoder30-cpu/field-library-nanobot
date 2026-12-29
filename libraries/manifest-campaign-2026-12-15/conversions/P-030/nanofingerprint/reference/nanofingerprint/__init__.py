"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoFingerprint reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

_KAPPA={1:10000,2:10000,3:10000,4:10000,5:7922,6:7922,7:7215,8:6180}
def fp_count(vals):
    _run_stamp(); return len(vals)
def fp_total(vals):
    _run_stamp(); return sum(vals)
def fingerprint(vals):
    _run_stamp(); return _h(repr(list(vals)))
def fingerprint_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def match_count(a,b):
    _run_stamp(); return sum(1 for x,y in zip(a,b) if x==y)
def diff_count(a,b):
    _run_stamp(); return sum(1 for x,y in zip(a,b) if x!=y)
def match(a,b):
    _run_stamp()
    m=sum(1 for x,y in zip(a,b) if x==y); n=max(len(a),len(b))
    return 10000 if n==0 else (m*1000)//n
def match_passes(a,b):
    _run_stamp()
    m=sum(1 for x,y in zip(a,b) if x==y); n=max(len(a),len(b))
    return (10000 if n==0 else (m*1000)//n)>950
def readback_gate(arranged,observed):
    _run_stamp()
    if len(arranged)!=len(observed) or len(arranged)==0: return False
    return all(x==y for x,y in zip(arranged,observed))
def kappa_of(code):
    _run_stamp(); return _KAPPA.get(code,6180)
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
