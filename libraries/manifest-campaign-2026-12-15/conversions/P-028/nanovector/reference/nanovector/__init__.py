"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoVector reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 7, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def ping_count(pings):
    _run_stamp(); return len(pings)
def range_total(pings):
    _run_stamp(); return sum(pings)
def nearest_range(pings):
    _run_stamp(); return min(pings) if pings else 0
def farthest_range(pings):
    _run_stamp(); return max(pings) if pings else 0
def closing_rate(pings):
    _run_stamp(); return pings[0]-pings[-1] if len(pings)>=2 else 0
def approach_flag(pings):
    _run_stamp(); return len(pings)>=2 and pings[-1]<pings[0]
def phase_noise_bound():
    _run_stamp(); return 500
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def compose_total(v,w):
    _run_stamp(); return sum(v)+sum(w)
def displace_step(address,step):
    _run_stamp(); return address+step
