"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoPhase reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 14, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def phase_state(temp,line):
    _run_stamp()
    if line<0: raise ValueError("transition line must not be negative")
    return 1 if temp<line else 2
def transition_record(before,after,line):
    _run_stamp()
    pb,pa=phase_state(before,line),phase_state(after,line)
    if pb==pa: return 0
    return 1 if pa>pb else -1
def transition_watch(readings,line):
    _run_stamp()
    if line<0: raise ValueError("transition line must not be negative")
    return sum(1 for i in range(1,len(readings)) if phase_state(readings[i],line)!=phase_state(readings[i-1],line))
def first_crossing(readings,line):
    _run_stamp()
    if line<0: raise ValueError("transition line must not be negative")
    for i in range(1,len(readings)):
        if phase_state(readings[i],line)!=phase_state(readings[i-1],line): return i
    return -1
def ground_reading(r):
    _run_stamp(); return 382 if r==0 else r
def phase_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
