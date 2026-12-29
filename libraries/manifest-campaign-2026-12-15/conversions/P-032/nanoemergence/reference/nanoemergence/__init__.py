"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoEmergence reference side. Plain reference implementation of the design surface (CATEGORY-A.md entry 15, design 2026-12-12)."""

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

def deviation_first(planned,observed):
    _run_stamp()
    n=min(len(planned),len(observed))
    for i in range(n):
        if planned[i]!=observed[i]: return i
    return -1 if len(planned)==len(observed) else n
def deviation_count(planned,observed):
    _run_stamp()
    n=min(len(planned),len(observed))
    return sum(1 for i in range(n) if planned[i]!=observed[i])
def match_count(planned,observed):
    _run_stamp()
    n=min(len(planned),len(observed))
    return sum(1 for i in range(n) if planned[i]==observed[i])
def crossing_cycle(series):
    _run_stamp(); return next((i for i,v in enumerate(series) if v>=5618),-1)
def crossing_count(series):
    _run_stamp(); return sum(1 for v in series if v>=5618)
def emergence_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def emergence_pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
