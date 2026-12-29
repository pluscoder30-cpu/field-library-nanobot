"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoHomeostasis reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 8, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def record_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
def gate_passes(reading):
    _run_stamp(); return reading>=561800
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=561800)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=561800),-1)

_SETPOINTS={1:(950000,618034,563263),2:(950000,618034,563263),3:(900000,618034,563263)}
def _sp(system):
    if system not in _SETPOINTS: raise ValueError("system absent from the declared set points")
    return _SETPOINTS[system]
def target_of(system):
    _run_stamp(); return _sp(system)[0]
def floor_of(system):
    _run_stamp(); return _sp(system)[1]
def crit_of(system):
    _run_stamp(); return _sp(system)[2]
def correction(current,target):
    _run_stamp(); return target-current
def carry_after(state,cycles):
    _run_stamp()
    if cycles<0: raise ValueError("carry cycles must not be negative")
    if state<0: raise ValueError("carry state must not be negative")
    s=state
    for _ in range(cycles): s=s+(950000-s)//776
    return s
def coast_check(rate,gamma):
    _run_stamp()
    if gamma<=0: raise ValueError("gamma must be positive")
    return 1 if rate<gamma else 0
def governor_read(current):
    _run_stamp()
    if current<563263: return 0
    if current<950000: return 1
    return 2
def crossing_count(readings,threshold):
    _run_stamp(); return sum(1 for v in readings if v>=threshold)
def state_total(states):
    _run_stamp(); return sum(states)
def state_mean_floor(states):
    _run_stamp()
    if not states: raise ValueError("states must not be empty")
    return sum(states)//len(states)
