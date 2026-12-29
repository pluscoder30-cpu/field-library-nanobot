"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoDisassembly reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 19, design 2026-12-12)."""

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

def _h2(a,b): return _h(repr([list(a),list(b)]))

def disassembly_count(vals):
    _run_stamp(); return len(vals)
def disassembly_total(vals):
    _run_stamp(); return sum(vals)
def disassembly_max(vals):
    _run_stamp(); return max(vals) if vals else 0
def disassembly_min(vals):
    _run_stamp(); return min(vals) if vals else 0
def disassembly_mean(vals):
    _run_stamp(); return sum(vals)//len(vals) if vals else 0
def gate_passes(r):
    _run_stamp(); return r>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)
def disassembly_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal

def disassembly_plan(vals):
    _run_stamp(); return sum(vals)
def separate(step,total):
    _run_stamp()
    if step<0 or step>=total: raise ValueError(f"separation refused: step {step} of {total}")
    return total-step-1
def parts_account(out_count,in_count):
    _run_stamp()
    if out_count!=in_count: raise ValueError(f"parts census unbalanced refused: out {out_count} in {in_count}")
    return True
