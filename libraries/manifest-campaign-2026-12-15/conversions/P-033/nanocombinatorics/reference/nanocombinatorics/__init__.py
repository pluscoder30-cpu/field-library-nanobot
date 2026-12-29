"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoCombinatorics reference side. Plain reference implementation of the design surface (CATEGORY-G.md entry 3, design 2026-12-12)."""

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
def _MUL(a,b): return a*b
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

def nanocombinatorics_count(vals):
    _run_stamp(); return _C(vals)
def nanocombinatorics_total(vals):
    _run_stamp(); return _T(vals)
def nanocombinatorics_max(vals):
    _run_stamp(); return _MX(vals)
def nanocombinatorics_min(vals):
    _run_stamp(); return _MN(vals)
def nanocombinatorics_mean(vals):
    _run_stamp(); return _MEAN(vals)
def gate_passes(r):
    _run_stamp(); return _GATE(r)
def count_gated(vals):
    _run_stamp(); return _GATED(vals)
def first_gated(vals):
    _run_stamp(); return _FIRSTGATED(vals)
def nanocombinatorics_seal(vals):
    _run_stamp(); return _SEAL(vals)
def seal_matches(vals,seal):
    _run_stamp(); return _SEALMATCH(vals,seal)


def nanocombinatorics_pair_diff(a,b):
    _run_stamp(); return _SUB(a,b)
def nanocombinatorics_floor_div(a,b):
    _run_stamp(); return _DIV(a,b)
def nanocombinatorics_seal_pair(a,b):
    _run_stamp(); return _SEAL2(a,b)
def seal_pair_matches(a,b,seal):
    _run_stamp(); return _SEALMATCH2(a,b,seal)

def comb_pair_count(vals):
    _run_stamp(); return _DIV(_MUL(_C(vals),_SUB(_C(vals),1)),2)
def comb_ordered_pairs(vals):
    _run_stamp(); return _MUL(_C(vals),_SUB(_C(vals),1))
def comb_standing(vals):
    _run_stamp(); return _GATED(vals)
def comb_resting(vals):
    _run_stamp(); return _SUB(_C(vals),_GATED(vals))
def comb_checked_count(vals):
    _run_stamp()
    for v in vals:
        if _EQ(v,0): raise ValueError("combinatorics refused: true zero")
    return _C(vals)
def comb_bridge_total(a,b):
    _run_stamp(); return _ADD(_T(a),_T(b))
