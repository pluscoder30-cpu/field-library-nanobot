"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoAttention reference side. Plain reference implementation of the design surface (CATEGORY-A.md entry 6, design 2026-12-12)."""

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


def _C(vals): return len(vals)
def _T(vals): return sum(vals)
def _MX(vals): return max(vals) if vals else 0
def _MN(vals): return min(vals) if vals else 0
def _MEAN(vals): return sum(vals)//len(vals) if vals else 0
def _ADD(a,b): return a+b
def _SUB(a,b): return a-b
def _NEG(a): return -a
def _ABS(a): return abs(a)
def _LE(a,b): return a<=b
def _GE(a,b): return a>=b
def _GT(a,b): return a>b
def _LT(a,b): return a<b
def _EQ(a,b): return a==b
def _DIV(a,b): return a//b
def _IDX(i): return i
def _SEAL(vals): return _h(repr(list(vals)))
def _SEAL2(a,b): return _h2(a,b)
def _SEALMATCH(vals,seal): return _h(repr(list(vals)))==seal
def _SEALMATCH2(a,b,seal): return _h2(a,b)==seal
def _GATED(vals): return sum(1 for v in vals if v>=5618)
def _FIRSTGATED(vals): return next((i for i,v in enumerate(vals) if v>=5618),-1)
def _GATE(r): return r>=5618
def _DIFFC(a,b): return _diff_count(a,b)
def _DIFFF(a,b): return _diff_first(a,b)

def attention_count(vals):
    _run_stamp(); return _C(vals)
def attention_total(vals):
    _run_stamp(); return _T(vals)
def attention_max(vals):
    _run_stamp(); return _MX(vals)
def attention_min(vals):
    _run_stamp(); return _MN(vals)
def attention_mean(vals):
    _run_stamp(); return _MEAN(vals)
def gate_passes(r):
    _run_stamp(); return _GATE(r)
def count_gated(vals):
    _run_stamp(); return _GATED(vals)
def first_gated(vals):
    _run_stamp(); return _FIRSTGATED(vals)
def attention_seal(vals):
    _run_stamp(); return _SEAL(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _SEALMATCH(vals,seal)

def attention_first_below(vals):
    _run_stamp()
    for i in range(_C(vals)):
        if _LT(vals[i],5618): return _IDX(i)
    return _IDX(-1)
def attention_target(vals):
    _run_stamp(); return _MN(vals)
def attention_budget_check(spent,budget):
    _run_stamp()
    if _GT(spent,budget): raise ValueError(f"attention refused: spent {spent} budget {budget}")
    return _IDX(spent)
def attention_demoted(received,acted):
    _run_stamp(); return _SUB(received,acted)
def attention_priority_total(vals):
    _run_stamp(); return _T(vals)
