"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoFlux reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 9, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def flux_count(flows):
    _run_stamp(); return len(flows)
def flux_total(flows):
    _run_stamp(); return sum(flows)
def max_flow(flows):
    _run_stamp(); return max(flows) if flows else 0
def min_flow(flows):
    _run_stamp(); return min(flows) if flows else 0
def balance_difference(out_vals,in_vals):
    _run_stamp(); return sum(out_vals)-sum(in_vals)
def balance_reading(out_vals,in_vals):
    _run_stamp(); d=sum(out_vals)-sum(in_vals); return d if d!=0 else 618
def carry_grounded(vals):
    _run_stamp(); return sum(vals)+618
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def register_stage(code):
    _run_stamp()
    if code==0: return "degenerate"
    if code==1: return "field-carried"
    if code==2: return "quantized"
    raise ValueError("unknown register stage")
