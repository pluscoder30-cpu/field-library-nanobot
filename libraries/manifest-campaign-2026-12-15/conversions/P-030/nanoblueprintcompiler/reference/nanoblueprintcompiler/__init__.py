"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoBlueprintCompiler reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

def program_count(steps):
    _run_stamp()
    if len(steps)%4!=0: raise ValueError("program form refused")
    return len(steps)//4
def program_total(steps):
    _run_stamp(); return sum(steps)
def _validate(steps):
    if len(steps)%4!=0: raise ValueError("program form refused")
    for i in range(0,len(steps),4):
        t,r,d,v=steps[i],steps[i+1],steps[i+2],steps[i+3]
        if t<1 or t>7: raise ValueError("technique outside law")
        if r==0: raise ValueError("rung 0 refused")
        if r<0 or r>9: raise ValueError("rung outside law")
        if d==0: raise ValueError("digit 0 refused")
        if d<0 or d>9: raise ValueError("digit outside law")
    return True
def validate_program(steps):
    _run_stamp(); return _validate(steps)
def compile(steps):
    _run_stamp(); _validate(steps); return _h(repr(list(steps)))
def seal_program(steps):
    _run_stamp(); _validate(steps); return _h(repr(list(steps)))
def seal_matches(steps,seal):
    _run_stamp(); return _h(repr(list(steps)))==seal
def quorum_gate(vals):
    _run_stamp(); return len(vals)>0 and all(v>=5618 for v in vals)
def quorum_count(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def dose_balanced(granted,served,owed):
    _run_stamp(); return served+owed==granted
def dose_owed(granted,served):
    _run_stamp(); return granted-served
def gate_passes(r):
    _run_stamp(); return r>=5618
