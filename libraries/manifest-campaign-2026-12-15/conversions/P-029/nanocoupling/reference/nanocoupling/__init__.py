"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCoupling reference side. Plain reference implementation of the design surface (CATEGORY-C.md entry 13, design 2026-12-12)."""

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

_KAPPA={1:10000,2:10000,3:10000,4:10000,5:7922,6:7922,7:7215,8:6180}
def _check_kappa(kappa):
    if kappa<0 or kappa>10000: raise ValueError("kappa outside [0, 1]")

def coupling_count(items):
    _run_stamp(); return len(items)

def coupling_total(vals):
    _run_stamp(); return sum(vals)

def coupling_max(vals):
    _run_stamp(); return max(vals) if vals else 0

def coupling_min(vals):
    _run_stamp(); return min(vals) if vals else 0

def gate_passes(reading):
    _run_stamp(); return reading>=5618

def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)

def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def couple_value(a,b,kappa):
    _run_stamp(); _check_kappa(kappa); return a+(b*kappa)//10000

def couple_total(a,b,kappa):
    _run_stamp(); _check_kappa(kappa); return sum(x+(y*kappa)//10000 for x,y in zip(a,b))

def kappa_of(code):
    _run_stamp(); return _KAPPA.get(code,6180)

def decouple_value(composed,base,kappa):
    _run_stamp(); _check_kappa(kappa)
    if kappa==0: raise ValueError("cannot decouple at kappa 0")
    return ((composed-base)*10000)//kappa
