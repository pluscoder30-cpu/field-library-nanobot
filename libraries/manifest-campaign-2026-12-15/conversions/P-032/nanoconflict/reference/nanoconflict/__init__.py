"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoConflict reference side. Plain reference implementation of the design surface (CATEGORY-A.md entry 17, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def conflict_first(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    for i in range(n):
        if a[i]!=b[i]: return i
    return -1 if len(a)==len(b) else n
def conflict_count(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    return sum(1 for i in range(n) if a[i]!=b[i])
def agreement_count(a,b):
    _run_stamp()
    n=min(len(a),len(b))
    return sum(1 for i in range(n) if a[i]==b[i])
def dissent_amount(agree,total):
    _run_stamp()
    if total<0: raise ValueError("roster must not be negative")
    if agree>total: raise ValueError("agreeing count must not exceed roster")
    if agree<0: raise ValueError("agreeing count must not be negative")
    return total-agree
def carrier_conflict(c1,c2):
    _run_stamp()
    if c1==c2: raise ValueError("conflict sealed at issue: two instructions to one carrier")
    return False
def conflict_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def conflict_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
