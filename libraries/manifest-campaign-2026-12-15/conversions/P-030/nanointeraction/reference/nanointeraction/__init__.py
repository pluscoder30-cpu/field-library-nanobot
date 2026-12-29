"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoInteraction reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 9, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def pair_strength(k1,k2,d):
    _run_stamp()
    if d<0: raise ValueError("distance must not be negative")
    if k1<0 or k2<0: raise ValueError("kappa must not be negative")
    return min(k1,k2)//(d+1)
def interaction_map(ks):
    _run_stamp(); return [pair_strength(ks[i],ks[j],j-i) for i in range(len(ks)) for j in range(i+1,len(ks))]
def map_count(ks):
    _run_stamp(); return len(interaction_map(ks))
def map_total(ks):
    _run_stamp(); return sum(interaction_map(ks))
def map_max(ks):
    _run_stamp(); m=interaction_map(ks); return max(m) if m else 0
def reach_count(ks,threshold):
    _run_stamp()
    if threshold<0: raise ValueError("threshold must not be negative")
    return sum(1 for s in interaction_map(ks) if s>=threshold)
def interaction_reach(ks,start):
    _run_stamp()
    if start<0 or start>=len(ks): raise ValueError("component index out of range")
    return sum(1 for j in range(len(ks)) if j!=start and pair_strength(ks[start],ks[j],abs(j-start))>=250)
def interaction_gate(k1,k2,d,required):
    _run_stamp()
    if required<0: raise ValueError("required strength must not be negative")
    return pair_strength(k1,k2,d)>=required
def interaction_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
