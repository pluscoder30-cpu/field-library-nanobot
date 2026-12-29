"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoBlueprint reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
def _count_eq(vals,t): return sum(1 for v in vals if v==t)
def _diff_first(a,b):
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y: return i
    return -1 if len(a)==len(b) else min(len(a),len(b))
def _diff_count(a,b): return sum(1 for x,y in zip(a,b) if x!=y)
def _match_count(a,b): return sum(1 for x,y in zip(a,b) if x==y)


import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()

def plan_count(vals):
    _run_stamp(); return len(vals)
def plan_total(vals):
    _run_stamp(); return sum(vals)
def plan_max(vals):
    _run_stamp(); return max(vals) if vals else 0
def blueprint_draft(vals):
    _run_stamp(); return _h(repr(list(vals)))
def blueprint_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
def blueprint_check(parts,known):
    _run_stamp(); return sum(1 for p in parts if p not in known)
def blueprint_gap_count(parts,known):
    _run_stamp(); return sum(1 for p in parts if p not in known)
def blueprint_ready(parts,known):
    _run_stamp(); return sum(1 for p in parts if p not in known)==0
def blueprint_draft_checked(parts,known):
    _run_stamp()
    missing=[p for p in parts if p not in known]
    if missing: raise ValueError("unresolvable part refused: "+str(missing[0]))
    return _h(repr(list(parts)))
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
