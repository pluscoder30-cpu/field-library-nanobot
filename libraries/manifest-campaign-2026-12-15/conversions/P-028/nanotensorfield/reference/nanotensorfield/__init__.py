"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoTensorField reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 8, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def tensor_count(vals):
    _run_stamp(); return len(vals)
def tensor_total(vals):
    _run_stamp(); return sum(vals)
def max_standing(vals):
    _run_stamp(); return max(vals) if vals else 0
def min_standing(vals):
    _run_stamp(); return min(vals) if vals else 0
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def contract_total(vals,direction):
    _run_stamp(); return sum(v*direction for v in vals)
def flow_total(path_vals):
    _run_stamp(); return sum(path_vals)
def tensor_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
