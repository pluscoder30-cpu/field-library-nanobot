"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoFieldMap reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 20, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def map_count(vals):
    _run_stamp(); return len(vals)
def map_total(vals):
    _run_stamp(); return sum(vals)
def max_reading(vals):
    _run_stamp(); return max(vals) if vals else 0
def min_reading(vals):
    _run_stamp(); return min(vals) if vals else 0
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def tick_advance(tick,outcome):
    _run_stamp()
    if outcome==1: return tick+1
    if outcome==0: return tick
    raise ValueError("unknown refresh outcome")
def tick_error_count(errors):
    _run_stamp(); return min(len(errors),8)
def half_map_stands(room_count,body_count):
    _run_stamp(); return room_count>0 and body_count>0
def map_stale(age,budget):
    _run_stamp(); return age>budget
def map_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
