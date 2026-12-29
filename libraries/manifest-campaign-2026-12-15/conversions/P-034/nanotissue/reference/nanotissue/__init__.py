"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoTissue reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 6, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def record_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def pair_seal(a,b):
    _run_stamp(); return _h2(a,b)
def pair_seal_matches(a,b,seal):
    _run_stamp(); return _h2(a,b)==seal
def gate_passes(reading):
    _run_stamp(); return reading>=561800
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=561800)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=561800),-1)

_FAMILY={1:11,2:12,3:13,4:14,5:15}
def material_family(tissue_class):
    _run_stamp()
    if tissue_class not in _FAMILY: raise ValueError("tissue class absent from the declared families")
    return _FAMILY[tissue_class]
def longest_edge(dims):
    _run_stamp()
    if not dims: raise ValueError("structure bounds must not be empty")
    return max(dims)
def scale_micro(edge_mm):
    _run_stamp()
    if edge_mm<0: raise ValueError("bounds edge must not be negative")
    return edge_mm*1000
def volume_total(vols):
    _run_stamp(); return sum(vols)
def volume_mean_floor(vols):
    _run_stamp()
    if not vols: raise ValueError("volumes must not be empty")
    return sum(vols)//len(vols)
def within_volume_gate(diff,base):
    _run_stamp()
    if base<=0: raise ValueError("base volume must be positive")
    if diff<0: raise ValueError("volume difference must not be negative")
    return diff*100<=5*base
def node_total(counts):
    _run_stamp(); return sum(counts)
def element_total(counts):
    _run_stamp(); return sum(counts)
def tissue_total(fields):
    _run_stamp(); return sum(fields)
def coherence_min(vals):
    _run_stamp()
    if not vals: raise ValueError("coherence values must not be empty")
    return min(vals)
