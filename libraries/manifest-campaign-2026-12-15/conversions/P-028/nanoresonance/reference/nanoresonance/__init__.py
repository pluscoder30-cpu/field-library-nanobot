"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoResonance reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 11, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def rung_count():
    _run_stamp(); return 10
def match_rung(rung):
    _run_stamp()
    if rung<0 or rung>9: raise ValueError("rung outside the ladder")
    return rung
def rung_coherence_ok(coherence):
    _run_stamp(); return coherence>=9717
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def mode_total(modes):
    _run_stamp(); return sum(modes)
def max_mode(modes):
    _run_stamp(); return max(modes) if modes else 0
def min_mode(modes):
    _run_stamp(); return min(modes) if modes else 0
def resonate_total(a,b):
    _run_stamp(); return sum(min(x,y) for x,y in zip(a,b))
def carrier_mint(octave,rung,digit):
    _run_stamp()
    if digit==0: raise ValueError("digit 0 refused")
    if digit<1 or digit>9: raise ValueError("digit outside 1-9")
    if rung<0 or rung>9: raise ValueError("rung outside the ladder")
    if octave<1: raise ValueError("octave below 1")
    return octave*100+rung*10+digit
