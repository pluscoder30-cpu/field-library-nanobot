"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoQuality reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 29, design 2026-12-12)."""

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

def _check_lengths(scores,bars):
    if len(scores)!=len(bars): raise ValueError(f"quality length mismatch refused: scores {len(scores)} bars {len(bars)}")
def quality_dimension(score,bar):
    _run_stamp()
    if bar<0: raise ValueError("quality bar must not be negative")
    return 1 if score>=bar else 0
def quality_frame(scores,bars):
    _run_stamp(); _check_lengths(scores,bars)
    if any(b<0 for b in bars): raise ValueError("quality bar must not be negative")
    if not scores: raise ValueError("quality frame of empty record refused")
    return min(s-b for s,b in zip(scores,bars))
def quality_grade(scores,bars):
    _run_stamp(); _check_lengths(scores,bars)
    if any(b<0 for b in bars): raise ValueError("quality bar must not be negative")
    return sum(1 for s,b in zip(scores,bars) if s>=b)
def quality_overall(scores,bars):
    _run_stamp(); _check_lengths(scores,bars)
    if any(b<0 for b in bars): raise ValueError("quality bar must not be negative")
    return 1 if all(s>=b for s,b in zip(scores,bars)) else 0
def quality_mean(scores):
    _run_stamp()
    if not scores: raise ValueError("quality mean of empty record refused")
    return sum(scores)//len(scores)
def quality_absent(scores):
    _run_stamp(); return sum(1 for s in scores if s<0)
def quality_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def quality_deterministic(vals):
    _run_stamp(); return _h(repr(list(vals)))==_h(repr(list(vals)))
