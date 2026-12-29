"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoWave reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 12, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def tap_count(series):
    _run_stamp(); return len(series)
def tap_total(series):
    _run_stamp(); return sum(series)
def max_tap(series):
    _run_stamp(); return max(series) if series else 0
def min_tap(series):
    _run_stamp(); return min(series) if series else 0
def propagated_total(vals,steps):
    _run_stamp()
    if steps<0: raise ValueError("steps below zero")
    return sum(max(v-steps*10,100) for v in vals)
def interfere_total(a,b):
    _run_stamp(); return sum(x+y for x,y in zip(a,b))
def cir_peak(series):
    _run_stamp(); return max(series) if series else 0
def cir_peak_index(series):
    _run_stamp(); return series.index(max(series)) if series else -1
def ambiguity_total(a,b):
    _run_stamp(); return sum(abs(x-y) for x,y in zip(a,b))
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
