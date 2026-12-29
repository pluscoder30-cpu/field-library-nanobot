"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoProtein reference side. Plain reference implementation of the design surface (CATEGORY-E.md entry 4, design 2026-12-12)."""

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

_GENE_TABLE={101:201,102:202,103:203,425:434}
def resolve_protein(gene):
    _run_stamp()
    if gene not in _GENE_TABLE: raise ValueError("gene absent from the carried tables")
    return _GENE_TABLE[gene]
def conformation_delta(before,after):
    _run_stamp()
    if len(before)!=len(after): raise ValueError("conformation lengths must agree")
    return sum(abs(a-b) for a,b in zip(before,after))
def conformation_total(segments):
    _run_stamp(); return sum(segments)
def misfold_check(reading):
    _run_stamp(); return reading<561800
def misfold_count(readings):
    _run_stamp(); return sum(1 for v in readings if v<561800)
def binding_total(strengths):
    _run_stamp(); return sum(strengths)
def binding_mean_floor(strengths):
    _run_stamp()
    if not strengths: raise ValueError("binding strengths must not be empty")
    return sum(strengths)//len(strengths)
def binding_max(strengths):
    _run_stamp()
    if not strengths: raise ValueError("binding strengths must not be empty")
    return max(strengths)
def subfloor_count(segments):
    _run_stamp(); return sum(1 for v in segments if v<618034)
def segment_mean_floor(segments):
    _run_stamp()
    if not segments: raise ValueError("conformation segments must not be empty")
    return sum(segments)//len(segments)
