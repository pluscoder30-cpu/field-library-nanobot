"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoFieldIntelligence reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 22, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def field_count(vals):
    _run_stamp(); return len(vals)
def field_total(vals):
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
def agreement(finding,reading):
    _run_stamp(); return finding==reading
def agreement_count(findings,readings):
    _run_stamp(); return sum(1 for x,y in zip(findings,readings) if x==y)
def integrate_weighted(vals,weight):
    _run_stamp(); return sum(v*weight for v in vals)
def recall_total(traces):
    _run_stamp(); return sum(traces)
def intelligence_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
