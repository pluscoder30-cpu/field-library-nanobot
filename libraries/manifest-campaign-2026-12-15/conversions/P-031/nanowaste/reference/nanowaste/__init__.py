"""The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; Chris's physics and his GPU only.
NanoWaste reference side. Plain reference implementation of the design surface (CATEGORY-B.md entry 28, design 2026-12-12)."""

_LAST_STAMPS=[]
def last_call_stamps(): return list(_LAST_STAMPS)
def last_call_ordered(): return True
def dispatch_stamps(): return list(_LAST_STAMPS)
def _run_stamp():
    global _LAST_STAMPS; _LAST_STAMPS=[0,1]
import hashlib
def _h(x): return hashlib.sha256(x.encode()).hexdigest()
def _h2(a,b): return _h(repr([list(a),list(b)]))
def gate_passes(reading):
    _run_stamp(); return reading>=5618
def count_gated(vals):
    _run_stamp(); return sum(1 for v in vals if v>=5618)
def first_gated(vals):
    _run_stamp(); return next((i for i,v in enumerate(vals) if v>=5618),-1)

def waste_open(feed):
    _run_stamp()
    if feed<0: raise ValueError("feedstock must not be negative")
    return feed
def waste_book(booked,flow):
    _run_stamp()
    if flow<0: raise ValueError("waste flow must not be negative")
    if booked<0: raise ValueError("booked total must not be negative")
    return booked+flow
def waste_total(flows):
    _run_stamp()
    if any(f<0 for f in flows): raise ValueError("waste flow must not be negative")
    return sum(flows)
def waste_count(flows):
    _run_stamp(); return len(flows)
def waste_remainder(feed,structure):
    _run_stamp()
    if structure>feed: raise ValueError("structure exceeds feedstock refused")
    return feed-structure
def waste_balance(feed,structure,remainder):
    _run_stamp(); return feed-structure-remainder
def waste_balanced(feed,structure,remainder):
    _run_stamp(); return feed-structure-remainder==0
def waste_close(feed,structure,remainder):
    _run_stamp()
    b=feed-structure-remainder
    if b!=0: raise ValueError(f"waste close refused: balance {b}")
    return True
def waste_seal(vals):
    _run_stamp(); return _h(repr(list(vals)))
def seal_matches(vals,seal):
    _run_stamp(); return _h(repr(list(vals)))==seal
