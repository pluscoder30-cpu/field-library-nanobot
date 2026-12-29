"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoGrammar reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 10, design 2026-12-12)."""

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

def parse(text):
    _run_stamp()
    if text=="": raise ValueError("grammar cannot say an empty arrangement")
    out=[]
    for tok in text.split("-"):
        if tok=="" or not tok.isdigit(): raise ValueError(f"unsayable token: {tok}")
        out.append(int(tok))
    return out
def express(vals):
    _run_stamp()
    if any(v<0 for v in vals): raise ValueError("arrangement values must not be negative")
    return "-".join(str(v) for v in vals)
def transform(vals,rule):
    _run_stamp()
    if rule==1: return [v+1 for v in vals]
    if rule==2: return [v*2 for v in vals]
    if rule==3: return list(reversed(vals))
    raise ValueError("unknown transform rule")
def dialect_id(name):
    _run_stamp()
    d={"recipe":1,"growth":2,"packet":3}
    if name not in d: raise ValueError(f"unknown dialect: {name}")
    return d[name]
def scale_milli(i):
    _run_stamp()
    if i<0: raise ValueError("index must not be negative")
    return [1000,618,382][i%3]
def arrangement_count(vals):
    _run_stamp(); return len(vals)
def arrangement_total(vals):
    _run_stamp(); return sum(vals)
def grammar_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
