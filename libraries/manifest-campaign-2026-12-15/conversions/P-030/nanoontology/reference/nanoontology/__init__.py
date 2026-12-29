"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoOntology reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 11, design 2026-12-12)."""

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

NAMES=["Fe3O4","Ag","Au","ZnO","TiO2","TiAgAu","CeO2","Si"]
CLASSES=[1,1,1,1,2,2,2,3]
RUNGS=[3,3,4,4,5,5,6,2]
PAIRS=[(1,0),(2,0),(5,1),(5,2),(6,3)]
def term_id(name):
    _run_stamp()
    if name not in NAMES: raise ValueError(f"unresolved term: {name}")
    return NAMES.index(name)+1
def term_name(i):
    _run_stamp()
    if i<1 or i>len(NAMES): raise ValueError("term id out of range")
    return NAMES[i-1]
def class_of(name):
    _run_stamp(); return CLASSES[term_id(name)-1]
def rung_of(name):
    _run_stamp(); return RUNGS[term_id(name)-1]
def part_of(child,parent):
    _run_stamp(); return (term_id(child)-1,term_id(parent)-1) in PAIRS
def spine_record(name):
    _run_stamp(); i=term_id(name); return (i,CLASSES[i-1],RUNGS[i-1])
def resolve_count(names):
    _run_stamp()
    for n in names: term_id(n)
    return len(names)
def spine_total(names):
    _run_stamp(); return sum(term_id(n) for n in names)
def ontology_seal(names):
    _run_stamp(); return _h(repr([term_id(n) for n in names]))
def seal_matches(names,seal):
    _run_stamp(); return _h(repr([term_id(n) for n in names]))==seal
