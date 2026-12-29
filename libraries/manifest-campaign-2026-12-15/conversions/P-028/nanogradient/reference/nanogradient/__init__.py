"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoGradient reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 10, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def step_total(vals):
    _run_stamp(); return sum(vals[i+1]-vals[i] for i in range(len(vals)-1)) if len(vals)>=2 else 0
def baseline_delta(read,baseline):
    _run_stamp(); return read-baseline
def peak_gradient(vals):
    _run_stamp(); return max((vals[i+1]-vals[i] for i in range(len(vals)-1)),default=0)
def peak_index(vals):
    _run_stamp()
    if len(vals)<2: return -1
    diffs=[vals[i+1]-vals[i] for i in range(len(vals)-1)]; return diffs.index(max(diffs))
def finding_count(vals,baseline,band):
    _run_stamp(); return sum(1 for v in vals if abs(v-baseline)>band)
def flat_flag(vals):
    _run_stamp(); return all(v==vals[0] for v in vals) if vals else True
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
